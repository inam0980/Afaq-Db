"""Integration tests: invoices still to be sent to ZATCA (simplified ones within 24 hours, BR-KSA-98)."""

import datetime as dt

import pytest
from django.urls import reverse
from django.utils import timezone

from customers.tests.factories import BusinessCustomerFactory, CustomerFactory
from invoicing.models import Invoice
from invoicing.tests.factories import invoice_with_lines, issued_invoice
from zatca import services
from zatca.models import EgsUnit, ZatcaDocument
from zatca.tests.fake_zatca import OTP, FakeZatca

pytestmark = pytest.mark.django_db


@pytest.fixture
def fake(settings):
    settings.ZATCA_API_URLS = {"sandbox": "", "simulation": "https://zatca.example/sim", "production": ""}
    zatca = FakeZatca()
    services.finish_onboarding(services.start_onboarding(environment="simulation", otp=OTP, transport=zatca),
                               transport=zatca)
    return zatca


def age(invoice, hours):
    Invoice.objects.filter(pk=invoice.pk).update(issued_at=timezone.now() - dt.timedelta(hours=hours))


def test_nothing_is_pending_without_an_onboarded_unit():
    issued_invoice(customer=CustomerFactory())
    assert services.pending_summary() is None
    services.setup_demo_egs()
    assert services.pending_summary() is None


def test_unsent_issued_invoices_after_onboarding_are_pending(fake):
    egs = EgsUnit.objects.get(is_active=True)
    before = issued_invoice(customer=CustomerFactory())
    Invoice.objects.filter(pk=before.pk).update(issued_at=egs.onboarded_at - dt.timedelta(days=1))
    unsent = issued_invoice(customer=CustomerFactory())
    generated = issued_invoice(customer=BusinessCustomerFactory())
    services.generate(generated)
    sent = issued_invoice(customer=CustomerFactory())
    services.submit(services.generate(sent), transport=fake)
    invoice_with_lines()                                            # draft: never pending

    assert set(services.pending_invoices()) == {unsent, generated}
    assert services.pending_summary() == {"count": 2, "overdue": 0}


def test_simplified_older_than_24_hours_is_overdue(fake):
    late = issued_invoice(customer=CustomerFactory())
    standard = issued_invoice(customer=BusinessCustomerFactory())
    EgsUnit.objects.update(onboarded_at=timezone.now() - dt.timedelta(days=3))
    age(late, 25)
    age(standard, 30)                                               # clearance has no 24-hour rule
    recent = issued_invoice(customer=CustomerFactory())
    age(recent, 23)
    assert services.pending_summary() == {"count": 3, "overdue": 1}


def test_rejected_documents_are_not_pending(fake):
    fake.fail.add("reporting")
    inv = issued_invoice(customer=CustomerFactory())
    doc = services.submit(services.generate(inv), transport=fake)
    assert doc.status == ZatcaDocument.Status.REJECTED
    assert services.pending_summary() is None


# --- dashboard and invoice list -------------------------------------------------------

def test_dashboard_warns_issuers_about_unsent_invoices(fake, client_with_perms):
    inv = issued_invoice(customer=CustomerFactory())
    age(inv, 30)
    EgsUnit.objects.update(onboarded_at=timezone.now() - dt.timedelta(days=3))
    page = client_with_perms("view_invoice", "issue_invoice").get(reverse("home")).content.decode()
    assert "zatca-warning" in page and "1 invoice" in page
    assert reverse("invoicing:list") + "?zatca=pending" in page


def test_dashboard_has_no_warning_for_others(fake, client_with_perms):
    issued_invoice(customer=CustomerFactory())
    page = client_with_perms("view_invoice").get(reverse("home")).content.decode()
    assert "zatca-warning" not in page


def test_dashboard_has_no_warning_when_all_sent(fake, client_with_perms):
    page = client_with_perms("view_invoice", "issue_invoice").get(reverse("home")).content.decode()
    assert "zatca-warning" not in page


def test_invoice_list_shows_zatca_status_and_filters_pending(fake, client_with_perms):
    sent = issued_invoice(customer=CustomerFactory())
    services.submit(services.generate(sent), transport=fake)
    unsent = issued_invoice(customer=CustomerFactory())
    client = client_with_perms("view_invoice")
    page = client.get(reverse("invoicing:list")).content.decode()
    assert "Reported to ZATCA" in page and "Not sent" in page

    page = client.get(reverse("invoicing:list") + "?zatca=pending").content.decode()
    assert unsent.number in page and sent.number not in page
