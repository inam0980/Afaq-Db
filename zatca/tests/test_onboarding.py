"""Integration tests: onboarding an EGS unit (OTP + CSR -> compliance CSID -> compliance checks ->
production CSID) against the fake ZATCA backend."""

import base64

import pytest
from cryptography import x509
from django.core.management import call_command
from lxml import etree

from zatca import api, services
from zatca.constants import NS
from zatca.models import EgsUnit
from zatca.tests.fake_zatca import OTP, FakeZatca

pytestmark = pytest.mark.django_db

URL = "https://zatca.example/e-invoicing/simulation"


@pytest.fixture(autouse=True)
def api_urls(settings):
    settings.ZATCA_API_URLS = {"sandbox": "https://zatca.example/e-invoicing/developer-portal",
                               "simulation": URL, "production": ""}
    settings.ZATCA_LOCATION = "JEMA7983"
    settings.ZATCA_BRANCH = "Afaq Jeddah Branch"
    settings.ZATCA_INDUSTRY = "Maintenance services"
    settings.ZATCA_INVOICE_TYPES = "1100"


def onboard(fake, environment="simulation", otp=OTP):
    egs = services.start_onboarding(environment=environment, otp=otp, transport=fake)
    return services.finish_onboarding(egs, transport=fake)


def test_full_onboarding_creates_the_active_unit():
    demo = services.setup_demo_egs()
    fake = FakeZatca()
    egs = onboard(fake)

    assert [c["name"] for c in fake.calls] == ["compliance_csid"] + ["compliance_invoice"] * 6 + ["production_csid"]
    egs.refresh_from_db()
    demo.refresh_from_db()
    assert egs.is_active and egs.is_onboarded and egs.onboarded_at
    assert not demo.is_active
    assert services.active_unit() == egs
    assert egs.environment == EgsUnit.Environment.SIMULATION
    assert egs.production_credentials.secret == "production-secret"
    assert egs.compliance_credentials.secret == "compliance-secret"
    assert egs.certificate_pem == api.certificate_pem(egs.production_token)
    raw = EgsUnit.objects.filter(pk=egs.pk).values("compliance_secret", "production_secret").get()
    assert "secret" not in raw["compliance_secret"] and "secret" not in raw["production_secret"]  # encrypted


def test_csr_carries_the_company_details():
    fake = FakeZatca()
    onboard(fake)
    csr = fake.csr
    subject = {a.oid._name: a.value for a in csr.subject}
    assert subject["organizationalUnitName"] == "Afaq Jeddah Branch"
    assert subject["organizationName"] == "AFAQ ALSIYANAH ALDAWLIYAH EST"
    details = csr.extensions.get_extension_for_class(x509.SubjectAlternativeName).value[0].value
    values = {a.oid.dotted_string: a.value for a in details}
    assert values["0.9.2342.19200300.100.1.1"] == "399999999900003"         # VAT number
    assert values["2.5.4.26"] == "JEMA7983" and values["2.5.4.12"] == "1100"
    assert values["2.5.4.4"].startswith("1-AfaqERP|2-")
    template = csr.extensions.get_extension_for_oid(x509.ObjectIdentifier("1.3.6.1.4.1.311.20.2")).value.value
    assert template.endswith(b"PREZATCA-Code-Signing")


def test_compliance_samples_are_chained_and_signed_with_the_compliance_certificate():
    fake = FakeZatca()
    onboard(fake)
    docs = [c for c in fake.calls if c["name"] == "compliance_invoice"]
    previous = None
    for icv, call in enumerate(docs, start=1):
        root = etree.fromstring(base64.b64decode(call["body"]["invoice"]))
        assert root.xpath("cac:AdditionalDocumentReference[cbc:ID='ICV']/cbc:UUID", namespaces=NS)[0].text == str(icv)
        pih = root.xpath("cac:AdditionalDocumentReference[cbc:ID='PIH']//cbc:EmbeddedDocumentBinaryObject",
                         namespaces=NS)[0].text
        if previous:
            assert pih == previous
        previous = call["body"]["invoiceHash"]
        assert call["headers"]["Authorization"] == api.Credentials(*next(iter(fake.tokens.items()))).header()


def test_wrong_otp_saves_nothing():
    fake = FakeZatca()
    with pytest.raises(services.OnboardingError, match="Invalid OTP"):
        services.start_onboarding(environment="simulation", otp="000000", transport=fake)
    assert not EgsUnit.objects.exists()


def test_failed_compliance_checks_keep_the_unit_for_a_retry():
    fake = FakeZatca(fail={"compliance_invoice"})
    egs = services.start_onboarding(environment="simulation", otp=OTP, transport=fake)
    with pytest.raises(services.OnboardingError) as exc:
        services.finish_onboarding(egs, transport=fake)
    assert len(exc.value.messages) == 6 and "FAKE-1" in exc.value.messages[0]
    assert "production_csid" not in [c["name"] for c in fake.calls]
    egs.refresh_from_db()
    assert not egs.is_active and not egs.is_onboarded and egs.compliance_token      # resume later, same OTP not needed

    fake.fail.clear()
    services.finish_onboarding(egs, transport=fake)
    egs.refresh_from_db()
    assert egs.is_active and egs.is_onboarded


def test_failed_production_csid_is_reported():
    fake = FakeZatca(fail={"production_csid"})
    egs = services.start_onboarding(environment="simulation", otp=OTP, transport=fake)
    with pytest.raises(services.OnboardingError, match="production_csid rejected"):
        services.finish_onboarding(egs, transport=fake)
    egs.refresh_from_db()
    assert not egs.is_onboarded


@pytest.mark.parametrize("environment, message", [
    ("demo", "Choose sandbox, simulation or production"),
    ("production", "not configured"),
])
def test_environment_must_be_real_and_configured(environment, message):
    with pytest.raises(services.OnboardingError, match=message):
        services.start_onboarding(environment=environment, otp=OTP, transport=FakeZatca())


def test_sandbox_uses_demo_identity_not_the_company(settings):
    settings.COMPANY_VAT_NUMBER = "310706514800003"
    settings.COMPANY_NAME = "Real Company"
    fake = FakeZatca()
    onboard(fake, environment="sandbox")
    details = fake.csr.extensions.get_extension_for_class(x509.SubjectAlternativeName).value[0].value
    assert {a.oid.dotted_string: a.value for a in details}["0.9.2342.19200300.100.1.1"] == services.SANDBOX_VAT
    xml = base64.b64decode(next(c for c in fake.calls if c["name"] == "compliance_invoice")["body"]["invoice"])
    assert b"310706514800003" not in xml and b"Real Company" not in xml
    assert settings.COMPANY_VAT_NUMBER == "310706514800003"           # restored afterwards


def test_finish_requires_a_started_unit():
    with pytest.raises(services.OnboardingError, match="no compliance certificate"):
        services.finish_onboarding(services.setup_demo_egs(), transport=FakeZatca())


def test_onboard_command(monkeypatch, capsys):
    fake = FakeZatca()
    monkeypatch.setattr(api, "urllib_transport", fake)
    call_command("zatca_onboard", "--environment", "simulation", "--otp", OTP)
    out = capsys.readouterr().out
    egs = EgsUnit.objects.get()
    assert egs.is_onboarded and "Onboarded" in out


def test_onboard_command_reports_failures_and_resumes(monkeypatch, capsys):
    from django.core.management import CommandError

    fake = FakeZatca(fail={"compliance_invoice"})
    monkeypatch.setattr(api, "urllib_transport", fake)
    with pytest.raises(CommandError, match="--resume"):
        call_command("zatca_onboard", "--environment", "simulation", "--otp", OTP)
    egs = EgsUnit.objects.get()
    assert "FAKE-1" in capsys.readouterr().err
    fake.fail.clear()
    call_command("zatca_onboard", "--resume", str(egs.pk))
    egs.refresh_from_db()
    assert egs.is_onboarded


def test_onboard_command_guards_production(monkeypatch):
    from django.core.management import CommandError

    with pytest.raises(CommandError, match="--confirm-production"):
        call_command("zatca_onboard", "--environment", "production", "--otp", OTP)
    with pytest.raises(CommandError, match="--otp"):
        call_command("zatca_onboard", "--environment", "simulation")
    with pytest.raises(CommandError, match="Invalid OTP"):
        monkeypatch.setattr(api, "urllib_transport", FakeZatca())
        call_command("zatca_onboard", "--environment", "simulation", "--otp", "999999")


def test_rejected_production_csid_message_is_shown(monkeypatch):
    fake = FakeZatca()
    egs = services.start_onboarding(environment="simulation", otp=OTP, transport=fake)
    monkeypatch.setattr(fake, "production_csid", lambda headers, payload: (400, {"message": "Invalid request ID"}))
    with pytest.raises(services.OnboardingError, match="HTTP 400 - Invalid request ID"):
        services.finish_onboarding(egs, transport=fake)


def test_wrong_compliance_secret_stops_with_the_http_error():
    fake = FakeZatca()
    egs = services.start_onboarding(environment="simulation", otp=OTP, transport=fake)
    egs.set_compliance(egs.compliance_token, "not-the-secret")
    egs.save()
    with pytest.raises(services.OnboardingError, match="401"):
        services.finish_onboarding(egs, transport=fake)


def test_onboard_command_argument_errors():
    from django.core.management import CommandError

    with pytest.raises(CommandError, match="No e-invoicing unit with ID 999"):
        call_command("zatca_onboard", "--resume", "999")
    with pytest.raises(CommandError, match="--environment"):
        call_command("zatca_onboard")


def test_csr_organization_is_the_vat_registered_taxpayer(settings):
    settings.ZATCA_ORGANIZATION_NAME = "مؤسسة مدارس الكوثر العالمية الأهلية"
    fake = FakeZatca()
    services.start_onboarding(environment="simulation", otp=OTP, transport=fake)
    subject = {a.oid._name: a.value for a in fake.csr.subject}
    assert subject["organizationName"] == "مؤسسة مدارس الكوثر العالمية الأهلية"
    assert subject["organizationalUnitName"] == "Afaq Jeddah Branch"


def test_sandbox_hides_the_taxpayer_name(settings):
    settings.ZATCA_ORGANIZATION_NAME = "مؤسسة مدارس الكوثر العالمية الأهلية"
    fake = FakeZatca()
    services.start_onboarding(environment="sandbox", otp=OTP, transport=fake)
    assert {a.oid._name: a.value for a in fake.csr.subject}["organizationName"] == "Demo Maintenance Est"


def test_samples_already_accepted_by_zatca_count_as_passed(monkeypatch):
    # A retry after a timeout: ZATCA already recorded the first sample and answers 406 "Submitted before".
    fake = FakeZatca()
    egs = services.start_onboarding(environment="simulation", otp=OTP, transport=fake)
    real = fake.compliance_invoice
    seen = []

    def first_was_submitted_before(headers, payload):
        seen.append(1)
        if len(seen) == 1:
            return 406, {"validationResults": {"status": "ERROR", "errorMessages": [
                {"type": "ERROR", "code": "Submitted before", "category": "Compliance-Check",
                 "message": "Compliance check already completed for STANDARD.", "status": "ERROR"}]},
                "clearanceStatus": "NOT_CLEARED"}
        return real(headers, payload)

    monkeypatch.setattr(fake, "compliance_invoice", first_was_submitted_before)
    services.finish_onboarding(egs, transport=fake)
    egs.refresh_from_db()
    assert egs.is_onboarded


def test_other_406_errors_still_fail(monkeypatch):
    fake = FakeZatca()
    egs = services.start_onboarding(environment="simulation", otp=OTP, transport=fake)
    monkeypatch.setattr(fake, "compliance_invoice", lambda headers, payload: (406, {"validationResults": {
        "errorMessages": [{"code": "Submitted before", "message": "x"}, {"code": "BR-KSA-09", "message": "y"}]}}))
    with pytest.raises(services.OnboardingError, match="BR-KSA-09"):
        services.finish_onboarding(egs, transport=fake)


def test_api_timeout_allows_slow_zatca_answers():
    assert api.TIMEOUT >= 90


def test_a_sample_zatca_does_not_answer_does_not_block_the_certificate(monkeypatch):
    # Seen on the real simulation server: the standard debit note sample never answers, yet ZATCA
    # issues the production CSID. A timeout is reported, the other samples still go, and the CSID is saved.
    fake = FakeZatca()
    egs = services.start_onboarding(environment="simulation", otp=OTP, transport=fake)
    real = fake.compliance_invoice
    sent = []

    def debit_hangs(headers, payload):
        sent.append(1)
        if len(sent) == 3:
            raise api.ZatcaApiError("Could not reach ZATCA: The read operation timed out")
        return real(headers, payload)

    monkeypatch.setattr(fake, "compliance_invoice", debit_hangs)
    services.finish_onboarding(egs, transport=fake)
    egs.refresh_from_db()
    assert len(sent) == 6 and egs.is_onboarded


def test_timeouts_are_named_when_zatca_refuses_the_certificate(monkeypatch):
    fake = FakeZatca(fail={"production_csid"})
    egs = services.start_onboarding(environment="simulation", otp=OTP, transport=fake)
    real = fake.compliance_invoice
    sent = []

    def debit_hangs(headers, payload):
        sent.append(1)
        if len(sent) == 3:
            raise api.ZatcaApiError("Could not reach ZATCA: The read operation timed out")
        return real(headers, payload)

    monkeypatch.setattr(fake, "compliance_invoice", debit_hangs)
    with pytest.raises(services.OnboardingError) as exc:
        services.finish_onboarding(egs, transport=fake)
    text = " ".join(exc.value.messages)
    assert "standard debit: Could not reach ZATCA" in text and "production_csid rejected" in text


def test_production_token_is_saved_before_anything_else(monkeypatch):
    # ZATCA issues the production CSID only once: keep it even if a later step fails.
    fake = FakeZatca()
    egs = services.start_onboarding(environment="simulation", otp=OTP, transport=fake)
    real_pem = api.certificate_pem

    def broken(token):
        if fake.tokens.get(token) == "production-secret":
            raise ValueError("unexpected certificate format")
        return real_pem(token)

    monkeypatch.setattr(api, "certificate_pem", broken)
    with pytest.raises(services.OnboardingError, match="saved"):
        services.finish_onboarding(egs, transport=fake)
    egs.refresh_from_db()
    assert egs.production_token and egs.production_credentials.secret == "production-secret"
