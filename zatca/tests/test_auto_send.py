"""Integration tests: issuing an invoice signs it and sends it to ZATCA straight away, when a live unit is in use."""

from io import StringIO

import pytest
from django.core.management import CommandError, call_command
from django.urls import reverse

from customers.tests.factories import BusinessCustomerFactory, CustomerFactory
from invoicing.models import Invoice
from invoicing.services import create_credit_note
from invoicing.tests.factories import InvoiceFactory, invoice_with_lines, issued_invoice
from zatca import api, services
from zatca.models import EgsUnit, ZatcaDocument
from zatca.tests.conftest import offline
from zatca.tests.fake_zatca import FakeZatca

pytestmark = pytest.mark.django_db

Status = ZatcaDocument.Status


@pytest.fixture
def issuer(client_with_perms):
    return client_with_perms("view_invoice", "issue_invoice")


def issue_via_page(client, inv):
    return client.post(reverse("invoicing:issue", args=[inv.pk]), follow=True)


def messages_of(response):
    return [(m.level_tag, str(m)) for m in response.context["messages"]]


# --- the service ------------------------------------------------------------------------

def test_send_now_reports_a_simplified_invoice(live):
    doc = services.send_now(issued_invoice(customer=CustomerFactory()))
    assert doc.status == Status.REPORTED and [c["name"] for c in live.calls] == ["reporting"]


def test_send_now_clears_a_standard_invoice(live):
    doc = services.send_now(issued_invoice(customer=BusinessCustomerFactory()))
    assert doc.status == Status.CLEARED


def test_send_now_sends_a_signed_unsent_document(live):
    inv = issued_invoice(customer=CustomerFactory())
    doc = services.generate(inv)
    assert services.send_now(inv) == doc
    doc.refresh_from_db()
    assert doc.status == Status.REPORTED


def test_send_now_leaves_sent_and_rejected_documents_alone(live):
    sent = issued_invoice(customer=CustomerFactory())
    services.send_now(sent)
    live.fail.add("reporting")
    refused = issued_invoice(customer=CustomerFactory())
    services.send_now(refused)
    live.calls.clear()
    assert services.send_now(sent).status == Status.REPORTED
    assert services.send_now(refused).status == Status.REJECTED
    assert live.calls == []


def test_send_now_does_nothing_while_paused(live):
    EgsUnit.objects.update(is_active=False)
    inv = issued_invoice(customer=CustomerFactory())
    assert services.send_now(inv) is None
    assert not ZatcaDocument.objects.exists() and live.calls == []


def test_send_now_does_nothing_with_a_demo_unit(monkeypatch):
    fake = FakeZatca()
    monkeypatch.setattr(api, "urllib_transport", fake)
    services.setup_demo_egs()
    assert services.send_now(issued_invoice()) is None
    assert not ZatcaDocument.objects.exists() and fake.calls == []


def test_send_now_can_be_switched_off(live, settings):
    settings.ZATCA_AUTO_SEND = False
    assert services.send_now(issued_invoice()) is None
    assert not ZatcaDocument.objects.exists()


def test_send_now_ignores_drafts(live):
    assert services.send_now(invoice_with_lines()) is None
    assert not ZatcaDocument.objects.exists()


# --- issuing on the invoice page -----------------------------------------------------------

def test_issuing_sends_the_invoice(live, issuer):
    inv = invoice_with_lines(customer=CustomerFactory())
    response = issue_via_page(issuer, inv)
    inv.refresh_from_db()
    assert inv.status == Invoice.Status.ISSUED
    assert ZatcaDocument.objects.get(invoice=inv).status == Status.REPORTED
    assert ("success", "Reported to ZATCA") in messages_of(response)


def test_issuing_a_b2b_invoice_clears_it_and_allows_printing(live, issuer):
    inv = invoice_with_lines(customer=BusinessCustomerFactory())
    response = issue_via_page(issuer, inv)
    assert ZatcaDocument.objects.get(invoice=inv).status == Status.CLEARED
    assert "window.print()" in response.content.decode()


def test_issuing_while_paused_sends_nothing(live, issuer):
    EgsUnit.objects.update(is_active=False)
    inv = invoice_with_lines(customer=CustomerFactory())
    response = issue_via_page(issuer, inv)
    inv.refresh_from_db()
    assert inv.status == Invoice.Status.ISSUED
    assert not ZatcaDocument.objects.exists() and live.calls == []
    assert [level for level, _ in messages_of(response)] == ["success"]


def test_zatca_offline_still_issues_the_invoice(live, issuer, monkeypatch):
    monkeypatch.setattr(api, "urllib_transport", offline)
    inv = invoice_with_lines(customer=CustomerFactory())
    response = issue_via_page(issuer, inv)
    inv.refresh_from_db()
    assert inv.status == Invoice.Status.ISSUED
    assert ZatcaDocument.objects.get(invoice=inv).status == Status.GENERATED
    assert any(level == "warning" and "Could not send to ZATCA" in text for level, text in messages_of(response))
    assert inv in services.pending_invoices()


def test_rejection_on_issue_is_an_error(live, issuer):
    live.fail.add("reporting")
    response = issue_via_page(issuer, invoice_with_lines(customer=CustomerFactory()))
    assert ("error", "Rejected by ZATCA") in messages_of(response)


def test_failed_issue_sends_nothing(live, issuer):
    inv = InvoiceFactory()                                      # no lines: cannot be issued
    issue_via_page(issuer, inv)
    assert not ZatcaDocument.objects.exists() and live.calls == []


def test_credit_notes_are_sent_on_issue(live, issuer):
    original = issued_invoice(customer=BusinessCustomerFactory())
    services.send_now(original)
    note = create_credit_note(original, original.issued_by, "Returned parts")
    issue_via_page(issuer, note)
    assert ZatcaDocument.objects.get(invoice=note).status == Status.CLEARED


# --- zatca_send_pending (scheduled retry) ----------------------------------------------------

def run_send_pending():
    out = StringIO()
    try:
        call_command("zatca_send_pending", stdout=out)
    except CommandError as exc:
        return out.getvalue(), exc
    return out.getvalue(), None


def test_send_pending_sends_everything_waiting(live):
    unsent = issued_invoice(customer=CustomerFactory())
    signed = issued_invoice(customer=BusinessCustomerFactory())
    services.generate(signed)
    out, error = run_send_pending()
    assert error is None and "2 sent" in out
    assert ZatcaDocument.objects.get(invoice=unsent).status == Status.REPORTED
    assert ZatcaDocument.objects.get(invoice=signed).status == Status.CLEARED


def test_send_pending_keeps_going_and_fails_at_the_end(live):
    refused = issued_invoice(customer=CustomerFactory())
    live.fail.add("reporting")
    services.send_now(refused)                                   # rejected: not pending any more
    waiting = issued_invoice(customer=CustomerFactory())
    cleared = issued_invoice(customer=BusinessCustomerFactory())
    out, error = run_send_pending()
    assert ZatcaDocument.objects.get(invoice=cleared).status == Status.CLEARED
    assert ZatcaDocument.objects.get(invoice=waiting).status == Status.REJECTED
    assert waiting.number in out and "Rejected by ZATCA" in out
    assert error is not None and "1 not accepted" in str(error)


def test_send_pending_offline_fails(live, monkeypatch):
    issued_invoice(customer=CustomerFactory())
    monkeypatch.setattr(api, "urllib_transport", offline)
    out, error = run_send_pending()
    assert "Could not send to ZATCA" in out and error is not None


def test_send_pending_with_nothing_to_send(live):
    out, error = run_send_pending()
    assert error is None and "Nothing to send" in out


def test_send_pending_while_paused_sends_nothing(live):
    issued_invoice(customer=CustomerFactory())
    EgsUnit.objects.update(is_active=False)
    out, error = run_send_pending()
    assert error is None and "Nothing to send" in out and live.calls == []
