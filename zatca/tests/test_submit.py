"""Integration tests: sending signed documents to ZATCA (reporting / clearance) and the invoice page."""

import pytest
from django.core.exceptions import ValidationError
from django.urls import reverse

from customers.tests.factories import BusinessCustomerFactory, CustomerFactory
from invoicing.tests.factories import issued_invoice
from zatca import api, services
from zatca.models import ZatcaDocument
from zatca.tests.fake_zatca import OTP, FakeZatca

pytestmark = pytest.mark.django_db


@pytest.fixture
def fake(settings):
    settings.ZATCA_API_URLS = {"sandbox": "", "simulation": "https://zatca.example/sim", "production": ""}
    settings.ZATCA_LOCATION = "JEMA7983"
    zatca = FakeZatca()
    egs = services.start_onboarding(environment="simulation", otp=OTP, transport=zatca)
    services.finish_onboarding(egs, transport=zatca)
    zatca.calls.clear()
    return zatca


def simplified_doc():
    return services.generate(issued_invoice(customer=CustomerFactory()))


def standard_doc():
    return services.generate(issued_invoice(customer=BusinessCustomerFactory()))


def test_new_documents_are_signed_by_the_onboarded_unit(fake):
    doc = simplified_doc()
    assert doc.egs.is_onboarded and doc.icv == 1
    assert services.local_check(doc) == []


def test_simplified_invoice_is_reported(fake):
    doc = services.submit(simplified_doc(), transport=fake)
    assert [c["name"] for c in fake.calls] == ["reporting"]
    assert fake.calls[0]["body"]["uuid"] == str(doc.uuid)
    assert doc.status == ZatcaDocument.Status.REPORTED and doc.submitted_at
    assert doc.response["validationResults"]["warningMessages"][0]["code"] == "BR-KSA-98"


def test_standard_invoice_is_cleared_and_the_stamped_copy_kept(fake):
    doc = standard_doc()
    original_qr = doc.qr
    doc = services.submit(doc, transport=fake)
    assert [c["name"] for c in fake.calls] == ["clearance"]
    assert doc.status == ZatcaDocument.Status.CLEARED
    assert "stamped by ZATCA" in doc.cleared_xml
    assert doc.qr == original_qr                     # the fake keeps the QR; ZATCA's copy's QR is used


def test_cleared_copy_qr_replaces_ours(fake, monkeypatch):
    doc = standard_doc()
    real_clearance = fake.clearance

    def stamped(headers, payload):
        status, data = real_clearance(headers, payload)
        import base64
        xml = base64.b64decode(data["clearedInvoice"]).replace(doc.qr.encode(), b"WkFUQ0EtUVI=")
        return status, {**data, "clearedInvoice": base64.b64encode(xml).decode()}

    monkeypatch.setattr(fake, "clearance", stamped)
    doc = services.submit(doc, transport=fake)
    assert doc.qr == "WkFUQ0EtUVI="


def test_cleared_without_a_copy_keeps_our_qr(fake, monkeypatch):
    doc = standard_doc()
    monkeypatch.setattr(fake, "clearance", lambda headers, payload: (200, {"clearanceStatus": "CLEARED"}))
    sent = services.submit(doc, transport=fake)
    assert sent.status == ZatcaDocument.Status.CLEARED and sent.cleared_xml == "" and sent.qr == doc.qr


def test_clearance_switched_off_falls_back_to_reporting(fake):
    fake.fail.add("clearance_disabled")
    doc = services.submit(standard_doc(), transport=fake)
    assert [c["name"] for c in fake.calls] == ["clearance", "reporting"]
    assert doc.status == ZatcaDocument.Status.REPORTED


def test_rejection_is_recorded(fake):
    fake.fail.add("reporting")
    doc = services.submit(simplified_doc(), transport=fake)
    assert doc.status == ZatcaDocument.Status.REJECTED
    assert doc.errors == [{"code": "FAKE-1", "message": "reporting rejected by the fake"}]


def test_failed_call_leaves_the_document_unsent(fake, monkeypatch):
    doc = simplified_doc()

    def offline(*args):
        raise api.ZatcaApiError("Could not reach ZATCA: timeout")

    with pytest.raises(ValidationError, match="Could not send to ZATCA"):
        services.submit(doc, transport=offline)
    doc.refresh_from_db()
    assert doc.status == ZatcaDocument.Status.GENERATED and doc.submitted_at is None


def test_documents_are_sent_once(fake):
    doc = services.submit(simplified_doc(), transport=fake)
    with pytest.raises(ValidationError, match="already been sent"):
        services.submit(doc, transport=fake)


def test_demo_documents_cannot_be_sent():
    services.setup_demo_egs()
    with pytest.raises(ValidationError, match="not onboarded"):
        services.submit(simplified_doc(), transport=FakeZatca())


# --- views ------------------------------------------------------------------------

ISSUER = ("view_invoice", "issue_invoice")


def test_send_button_and_result_on_the_invoice_page(fake, client_with_perms, monkeypatch):
    monkeypatch.setattr(api, "urllib_transport", fake)
    client = client_with_perms(*ISSUER)
    doc = simplified_doc()
    page = client.get(doc.invoice.get_absolute_url()).content.decode()
    assert reverse("zatca:submit", args=[doc.pk]) in page

    response = client.post(reverse("zatca:submit", args=[doc.pk]), follow=True)
    doc.refresh_from_db()
    assert doc.status == ZatcaDocument.Status.REPORTED
    page = response.content.decode()
    assert "Reported to ZATCA" in page and "BR-KSA-98" in page
    assert reverse("zatca:submit", args=[doc.pk]) not in page


def test_rejected_errors_are_shown(fake, client_with_perms, monkeypatch):
    fake.fail.add("reporting")
    monkeypatch.setattr(api, "urllib_transport", fake)
    client = client_with_perms(*ISSUER)
    doc = simplified_doc()
    page = client.post(reverse("zatca:submit", args=[doc.pk]), follow=True).content.decode()
    assert "Rejected by ZATCA" in page and "FAKE-1" in page


def test_send_failure_is_a_message(fake, client_with_perms, monkeypatch):
    def offline(*args):
        raise api.ZatcaApiError("Could not reach ZATCA: timeout")

    monkeypatch.setattr(api, "urllib_transport", offline)
    client = client_with_perms(*ISSUER)
    doc = simplified_doc()
    response = client.post(reverse("zatca:submit", args=[doc.pk]), follow=True)
    assert any("Could not send to ZATCA" in str(m) for m in response.context["messages"])


def test_send_requires_permission_and_post(fake, client_with_perms):
    doc = simplified_doc()
    viewer = client_with_perms("view_invoice")
    assert viewer.post(reverse("zatca:submit", args=[doc.pk])).status_code == 403
    assert reverse("zatca:submit", args=[doc.pk]) not in viewer.get(doc.invoice.get_absolute_url()).content.decode()


def test_send_rejects_get(fake, client_with_perms):
    doc = simplified_doc()
    assert client_with_perms(*ISSUER).get(reverse("zatca:submit", args=[doc.pk])).status_code == 405
    doc.refresh_from_db()
    assert doc.status == ZatcaDocument.Status.GENERATED


def test_demo_document_has_no_send_button(client_with_perms):
    services.setup_demo_egs()
    doc = simplified_doc()
    page = client_with_perms(*ISSUER).get(doc.invoice.get_absolute_url()).content.decode()
    assert reverse("zatca:submit", args=[doc.pk]) not in page


def test_after_onboarding_new_documents_leave_the_demo_unit(settings):
    settings.ZATCA_API_URLS = {"sandbox": "", "simulation": "https://zatca.example/sim", "production": ""}
    demo = services.setup_demo_egs()
    old = simplified_doc()
    zatca = FakeZatca()
    real = services.finish_onboarding(services.start_onboarding(environment="simulation", otp=OTP, transport=zatca),
                                      transport=zatca)
    new = simplified_doc()
    assert old.egs == demo and new.egs == real
    assert new.icv == 1                              # the onboarded unit starts its own chain
