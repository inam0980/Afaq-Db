"""Integration tests: an invoice ZATCA rejected is corrected and sent again (new UUID and counter, same chain)."""

import pytest
from django.core.exceptions import ValidationError
from django.urls import reverse

from customers.models import Customer
from customers.tests.factories import BusinessCustomerFactory, CustomerFactory
from invoicing.tests.factories import issued_invoice
from zatca import api, services
from zatca.models import EgsUnit, ZatcaDocument, ZatcaRejection
from zatca.tests.conftest import offline

pytestmark = pytest.mark.django_db

Status = ZatcaDocument.Status


def rejected(live, customer_factory=BusinessCustomerFactory):
    live.fail.add("clearance")
    live.fail.add("reporting")
    doc = services.submit(services.generate(issued_invoice(customer=customer_factory())))
    live.fail.clear()
    assert doc.status == Status.REJECTED
    return doc


def test_rejected_invoice_is_signed_again_and_cleared(live):
    doc = rejected(live)
    first_uuid, first_icv = doc.uuid, doc.icv
    other = services.generate(issued_invoice(customer=CustomerFactory()))      # the chain moved on

    doc = services.resend(doc)

    assert doc.status == Status.CLEARED and doc.submitted_at
    assert doc.uuid != first_uuid and first_icv == 1 and doc.icv == 3
    assert doc.previous_hash == other.invoice_hash
    assert services.local_check(doc) == []
    egs = EgsUnit.objects.get(pk=doc.egs_id)
    assert (egs.last_icv, egs.last_hash) == (3, doc.invoice_hash)
    assert [c["name"] for c in live.calls][-1] == "clearance"
    assert live.calls[-1]["body"]["uuid"] == str(doc.uuid)


def test_rejected_simplified_invoice_is_reported_again(live):
    doc = services.resend(rejected(live, CustomerFactory))
    assert doc.status == Status.REPORTED


def test_the_rejected_attempt_is_kept(live):
    doc = rejected(live)
    before = (doc.uuid, doc.icv, doc.invoice_hash, doc.xml, doc.submitted_at)
    services.resend(doc)
    attempt = ZatcaRejection.objects.get()
    assert attempt.document == doc and attempt.egs == doc.egs
    assert (attempt.uuid, attempt.icv, attempt.invoice_hash, attempt.xml, attempt.submitted_at) == before
    assert attempt.errors == [{"code": "FAKE-1", "message": "clearance rejected by the fake"}]


def test_corrected_customer_details_are_used(live):
    doc = rejected(live)
    Customer.objects.filter(pk=doc.invoice.customer_id).update(street="Corrected Street", building_number="5678",
                                                               cr_number="1010101010")
    doc = services.resend(doc)
    doc.invoice.refresh_from_db()
    assert "5678 Corrected Street" in doc.invoice.buyer_address
    assert "Corrected Street" in doc.xml and "5678" in doc.xml
    assert doc.invoice.buyer_cr_number == "1010101010" and 'schemeID="CRN">1010101010<' in doc.xml
    change = doc.invoice.history.first()                       # the correction is in the invoice's audit trail
    assert change.history_change_reason == "Buyer details corrected after a ZATCA rejection"
    assert "5678 Corrected Street" in change.buyer_address


def test_incomplete_customer_details_stop_the_resend(live):
    doc = rejected(live)
    Customer.objects.filter(pk=doc.invoice.customer_id).update(street="")
    with pytest.raises(ValidationError):
        services.resend(doc)
    doc.refresh_from_db()
    assert doc.status == Status.REJECTED and doc.icv == 1
    assert EgsUnit.objects.get(pk=doc.egs_id).last_icv == 1
    assert not ZatcaRejection.objects.exists()


def test_rejected_again_keeps_every_attempt(live):
    doc = rejected(live)
    live.fail.add("clearance")
    doc = services.resend(doc)
    assert doc.status == Status.REJECTED and doc.icv == 2
    live.fail.clear()
    doc = services.resend(doc)
    assert doc.status == Status.CLEARED and doc.icv == 3
    assert sorted(ZatcaRejection.objects.values_list("icv", flat=True)) == [1, 2]


def test_only_rejected_documents_are_sent_again(live):
    doc = services.generate(issued_invoice(customer=CustomerFactory()))
    with pytest.raises(ValidationError, match="Only an invoice ZATCA rejected"):
        services.resend(doc)
    sent = services.submit(doc)
    with pytest.raises(ValidationError, match="Only an invoice ZATCA rejected"):
        services.resend(sent)


def test_resend_needs_a_unit_in_use(live):
    doc = rejected(live)
    EgsUnit.objects.update(is_active=False)
    with pytest.raises(ValidationError, match="No ZATCA e-invoicing unit"):
        services.resend(doc)
    doc.refresh_from_db()
    assert doc.status == Status.REJECTED


def test_offline_resend_leaves_a_signed_unsent_document(live, monkeypatch):
    doc = rejected(live)
    monkeypatch.setattr(api, "urllib_transport", offline)
    with pytest.raises(ValidationError, match="Could not send to ZATCA"):
        services.resend(doc)
    doc.refresh_from_db()
    assert doc.status == Status.GENERATED and doc.icv == 2 and doc.submitted_at is None
    assert doc.response is None and doc.errors == []           # the old rejection is not shown as current
    assert ZatcaRejection.objects.count() == 1


# --- views ---------------------------------------------------------------------------

ISSUER = ("view_invoice", "issue_invoice")


def resend_url(doc):
    return reverse("zatca:resend", args=[doc.pk])


def test_resend_button_on_a_rejected_invoice(live, client_with_perms):
    client = client_with_perms(*ISSUER)
    doc = rejected(live)
    html = client.get(doc.invoice.get_absolute_url()).content.decode()
    assert resend_url(doc) in html and "Correct and send again" in html

    response = client.post(resend_url(doc), follow=True)
    doc.refresh_from_db()
    assert doc.status == Status.CLEARED
    assert any("Cleared by ZATCA" in str(m) for m in response.context["messages"])
    assert resend_url(doc) not in response.content.decode()


def test_resend_errors_are_messages(live, client_with_perms):
    client = client_with_perms(*ISSUER)
    doc = rejected(live)
    Customer.objects.filter(pk=doc.invoice.customer_id).update(street="")
    response = client.post(resend_url(doc), follow=True)
    assert any(m.level_tag == "error" for m in response.context["messages"])


def test_rejected_again_is_an_error_message(live, client_with_perms):
    client = client_with_perms(*ISSUER)
    doc = rejected(live)
    live.fail.add("clearance")
    response = client.post(resend_url(doc), follow=True)
    assert [m.level_tag for m in response.context["messages"]] == ["error"]


def test_earlier_rejected_attempts_are_counted_on_the_page(live, client_with_perms):
    client = client_with_perms(*ISSUER)
    doc = rejected(live)
    live.fail.add("clearance")
    html = client.post(resend_url(doc), follow=True).content.decode()
    assert "1 earlier attempt was rejected by ZATCA." in html


def test_no_resend_button_once_sent(live, client_with_perms):
    doc = services.submit(services.generate(issued_invoice(customer=CustomerFactory())))
    html = client_with_perms(*ISSUER).get(doc.invoice.get_absolute_url()).content.decode()
    assert resend_url(doc) not in html


def test_resend_requires_permission(live, client_with_perms):
    doc = rejected(live)
    viewer = client_with_perms("view_invoice")
    assert resend_url(doc) not in viewer.get(doc.invoice.get_absolute_url()).content.decode()
    assert viewer.post(resend_url(doc)).status_code == 403
    doc.refresh_from_db()
    assert doc.status == Status.REJECTED


def test_resend_rejects_get(live, client_with_perms):
    doc = rejected(live)
    assert client_with_perms(*ISSUER).get(resend_url(doc)).status_code == 405
    doc.refresh_from_db()
    assert doc.status == Status.REJECTED
