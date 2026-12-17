"""Integration tests: a B2B (standard) invoice may only reach the buyer after ZATCA has cleared it."""

import datetime as dt

import pytest
from django.urls import reverse

from customers.tests.factories import BusinessCustomerFactory, CustomerFactory
from invoicing.models import Invoice
from invoicing.services import create_credit_note, issue
from invoicing.tests.factories import invoice_with_lines, issued_invoice
from zatca import services
from zatca.models import EgsUnit

pytestmark = pytest.mark.django_db

HOLD_TEXT = "NOT CLEARED BY ZATCA"


def b2b():
    return issued_invoice(customer=BusinessCustomerFactory())


# --- the rule ---------------------------------------------------------------------------

def test_standard_invoice_is_held_until_cleared(live):
    inv = b2b()
    assert services.clearance_hold(inv)
    doc = services.generate(inv)
    assert services.clearance_hold(inv)
    services.submit(doc)
    assert not services.clearance_hold(inv)


def test_rejected_standard_invoice_stays_held(live):
    live.fail.add("clearance")
    inv = b2b()
    services.submit(services.generate(inv))
    assert services.clearance_hold(inv)


def test_reported_because_clearance_is_off_is_released(live):
    live.fail.add("clearance_disabled")
    inv = b2b()
    services.submit(services.generate(inv))
    assert not services.clearance_hold(inv)


def test_simplified_invoices_are_never_held(live):
    inv = issued_invoice(customer=CustomerFactory())
    assert not services.clearance_hold(inv)
    services.generate(inv)
    assert not services.clearance_hold(inv)


def test_credit_note_of_a_standard_invoice_is_held(live):
    original = b2b()
    services.submit(services.generate(original))
    note = issue(create_credit_note(original, original.issued_by, "Price error"), original.issued_by)
    assert note.invoice_type == Invoice.Type.STANDARD
    assert services.clearance_hold(note)


def test_nothing_is_held_before_phase_2():
    inv = b2b()
    assert not services.clearance_hold(inv)
    services.setup_demo_egs()
    services.generate(inv)
    assert not services.clearance_hold(inv)


def test_nothing_new_is_held_while_the_unit_is_paused(live):
    EgsUnit.objects.update(is_active=False)
    assert not services.clearance_hold(b2b())


def test_a_signed_document_stays_held_after_a_pause(live):
    inv = b2b()
    services.generate(inv)
    EgsUnit.objects.update(is_active=False)
    assert services.clearance_hold(inv)


def test_invoices_issued_before_onboarding_are_not_held(live):
    inv = b2b()
    egs = EgsUnit.objects.get(is_active=True)
    Invoice.objects.filter(pk=inv.pk).update(issued_at=egs.onboarded_at - dt.timedelta(minutes=1))
    inv.refresh_from_db()
    assert not services.clearance_hold(inv)


def test_drafts_are_not_held(live):
    assert not services.clearance_hold(invoice_with_lines(customer=BusinessCustomerFactory()))


# --- the invoice page ----------------------------------------------------------------------

@pytest.fixture
def viewer(client_with_perms):
    return client_with_perms("view_invoice")


def page(client, inv):
    return client.get(reverse("invoicing:detail", args=[inv.pk])).content.decode()


def test_held_invoice_cannot_be_printed_and_says_so(live, viewer):
    html = page(viewer, b2b())
    assert "window.print()" not in html and "Print after ZATCA clearance" in html
    assert HOLD_TEXT in html and "غير معتمدة من هيئة الزكاة" in html
    assert 'aria-label="ZATCA QR code"' not in html


def test_cleared_invoice_prints_with_the_qr(live, viewer):
    inv = b2b()
    services.submit(services.generate(inv))
    html = page(viewer, inv)
    assert "window.print()" in html and HOLD_TEXT not in html
    assert 'aria-label="ZATCA QR code"' in html


def test_simplified_invoice_prints_before_it_is_reported(live, viewer):
    html = page(viewer, issued_invoice(customer=CustomerFactory()))
    assert "window.print()" in html and HOLD_TEXT not in html


def test_b2b_invoice_prints_before_phase_2(viewer):
    html = page(viewer, b2b())
    assert "window.print()" in html and HOLD_TEXT not in html
