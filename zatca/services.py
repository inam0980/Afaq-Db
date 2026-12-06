"""ZATCA services: onboarding an e-invoicing unit, generating signed documents in a strict chain
(each invoice gets the next counter, ICV, and carries the hash of the previous one, PIH), and
sending them to ZATCA (reporting for simplified, clearance for standard invoices)."""

import base64
import contextlib
import datetime as dt
import uuid

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import transaction
from django.db.models import Q
from django.test.utils import override_settings
from django.utils import timezone
from django.utils.translation import gettext as _
from lxml import etree

from invoicing.models import Invoice
from zatca import api, signing
from zatca.constants import FIRST_PIH, NS
from zatca.csr import CsrConfig, build_csr
from zatca.models import EgsUnit, ZatcaDocument
from zatca.samples import compliance_samples
from zatca.xml_builder import build_invoice

DEMO_NAME = "AFAQ-EGS-DEMO"
SOLUTION = "AfaqERP"
SOLUTION_VERSION = "1.0"
# The public developer sandbox only ever sees made-up seller details (ZATCA allows dummy VAT numbers there).
SANDBOX_VAT = "399999999900003"
SANDBOX_IDENTITY = dict(COMPANY_NAME="Demo Maintenance Est", COMPANY_VAT_NUMBER=SANDBOX_VAT,
                       COMPANY_CR_NUMBER="1010101010", COMPANY_STREET="Prince Sultan | الامير سلطان",
                       COMPANY_BUILDING_NO="2322", COMPANY_DISTRICT="Al-Murabba | المربع",
                       COMPANY_CITY="Riyadh | الرياض", COMPANY_POSTAL_CODE="23333", ZATCA_BRANCH="Demo Branch", ZATCA_ORGANIZATION_NAME="",
                       ZATCA_LOCATION="RRRD2929")
REAL_ENVIRONMENTS = (EgsUnit.Environment.SANDBOX, EgsUnit.Environment.SIMULATION, EgsUnit.Environment.PRODUCTION)


class OnboardingError(Exception):
    def __init__(self, messages):
        self.messages = [messages] if isinstance(messages, str) else list(messages)
        super().__init__(" ".join(self.messages))


def identity(environment):
    """Sandbox calls use demo seller details; every other environment the real company."""
    return override_settings(**SANDBOX_IDENTITY) if environment == EgsUnit.Environment.SANDBOX \
        else contextlib.nullcontext()


def client_for(environment, transport=None) -> api.Client:
    return api.Client(settings.ZATCA_API_URLS.get(environment, ""), transport=transport or api.urllib_transport)


def describe(result: api.Result) -> str:
    data = result.data
    parts = [f"{m.get('code', '')}: {m.get('message', '')}".strip(": ") for m in result.errors]
    parts += [str(e) for e in data.get("errors") or []]
    if not parts:
        parts = [str(data.get("message") or data.get("dispositionMessage") or data or "no details")]
    return f"HTTP {result.status} - " + "; ".join(parts)


def _already_checked(result: api.Result) -> bool:
    """A retried compliance sample that ZATCA had already accepted (the first answer was lost to a timeout)."""
    return result.status == 406 and bool(result.errors) and all(
        e.get("code") == "Submitted before" for e in result.errors)


def active_unit() -> EgsUnit | None:
    return EgsUnit.objects.filter(is_active=True).order_by("-pk").first()


def csr_config(unit_id) -> CsrConfig:
    vat = settings.COMPANY_VAT_NUMBER
    return CsrConfig(
        common_name=f"{SOLUTION}-{str(unit_id)[:8]}", serial_number=f"1-{SOLUTION}|2-{SOLUTION_VERSION}|3-{unit_id}",
        organization_identifier=vat, organization_unit=settings.ZATCA_BRANCH or settings.COMPANY_NAME,
        organization_name=settings.ZATCA_ORGANIZATION_NAME or settings.COMPANY_NAME, invoice_type=settings.ZATCA_INVOICE_TYPES,
        location=settings.ZATCA_LOCATION or settings.COMPANY_CITY, industry=settings.ZATCA_INDUSTRY)


def start_onboarding(*, environment: str, otp: str, transport=None) -> EgsUnit:
    """Step 1: new key + CSR, exchanged with the OTP for a compliance CSID. Saved as an inactive unit."""
    if environment not in REAL_ENVIRONMENTS:
        raise OnboardingError(_("Choose sandbox, simulation or production."))
    unit_id = uuid.uuid4()
    with identity(environment):
        config = csr_config(unit_id)
    key = signing.generate_private_key(settings.ZATCA_CURVE)
    try:
        result = client_for(environment, transport).compliance_csid(build_csr(key, config, environment=environment), otp)
    except api.ZatcaApiError as exc:
        raise OnboardingError(str(exc)) from exc
    token = result.data.get("binarySecurityToken")
    if not result.ok or not token:
        raise OnboardingError(describe(result))
    egs = EgsUnit(name=config.common_name, environment=environment, is_active=False,
                  certificate=api.certificate_pem(token), compliance_request_id=str(result.data.get("requestID", "")))
    egs.private_key_pem = key
    egs.set_compliance(token, result.data.get("secret", ""))
    egs.save()
    return egs


def finish_onboarding(egs: EgsUnit, transport=None) -> EgsUnit:
    """Steps 2-3: compliance checks with one sample of each document type, then the production CSID.
    Can be repeated after a failure without a new OTP."""
    credentials = egs.compliance_credentials
    if credentials is None:
        raise OnboardingError(_("This unit has no compliance certificate: start onboarding with an OTP."))
    client = client_for(egs.environment, transport)
    problems, unanswered, pih = [], [], FIRST_PIH
    with identity(egs.environment):
        for icv, doc in enumerate(compliance_samples(settings.ZATCA_INVOICE_TYPES), start=1):
            doc_uuid = str(uuid.uuid4())
            signed = signing.sign_invoice(build_invoice(doc, uuid=doc_uuid, icv=icv, pih=pih),
                                          egs.private_key_pem, egs.certificate_pem,
                                          simplified=doc.invoice_type == Invoice.Type.SIMPLIFIED)
            pih = signed.invoice_hash
            try:
                result = client.compliance_invoice(credentials, invoice_hash=signed.invoice_hash,
                                                   uuid=doc_uuid, xml=signed.xml)
            except api.ZatcaApiError as exc:     # e.g. ZATCA never answers one sample: go on, ZATCA decides below
                unanswered.append(f"{doc.invoice_type} {doc.kind}: {exc}")
                continue
            if not result.ok and not _already_checked(result):
                problems.append(f"{doc.invoice_type} {doc.kind}: {describe(result)}")
    if problems:
        raise OnboardingError(problems + unanswered)
    try:
        result = client.production_csid(credentials, compliance_request_id=egs.compliance_request_id)
    except api.ZatcaApiError as exc:
        raise OnboardingError(unanswered + [str(exc)]) from exc
    token = result.data.get("binarySecurityToken")
    if not result.ok or not token:
        raise OnboardingError(unanswered + [describe(result)])
    egs.set_production(token, result.data.get("secret", ""))      # ZATCA issues it only once: keep it first
    egs.save(update_fields=["production_token", "production_secret"])
    try:
        certificate = api.certificate_pem(token)
    except (ValueError, UnicodeError) as exc:
        raise OnboardingError(f"The production certificate was saved but could not be read: {exc}") from exc
    with transaction.atomic():
        EgsUnit.objects.exclude(pk=egs.pk).update(is_active=False)
        egs.certificate = certificate
        egs.onboarded_at, egs.is_active = timezone.now(), True
        egs.save()
    return egs


def setup_demo_egs() -> EgsUnit:
    """An offline demo unit with a self-signed certificate (not valid with ZATCA)."""
    existing = EgsUnit.objects.first()
    if existing:
        return existing
    key = signing.generate_private_key(settings.ZATCA_CURVE)
    egs = EgsUnit(name=DEMO_NAME, environment=EgsUnit.Environment.DEMO,
                  certificate=signing.demo_certificate(key, common_name=DEMO_NAME,
                                                       vat_number=settings.COMPANY_VAT_NUMBER))
    egs.private_key_pem = key
    egs.save()
    return egs


@transaction.atomic
def generate(invoice: Invoice) -> ZatcaDocument:
    inv = (Invoice.objects.select_for_update(of=("self",)).select_related("customer", "original")
           .get(pk=invoice.pk))
    if inv.is_draft:
        raise ValidationError(_("Issue the invoice before generating its ZATCA XML."))
    if ZatcaDocument.objects.filter(invoice=inv).exists():
        raise ValidationError(_("The ZATCA XML for this invoice has already been generated."))
    egs = EgsUnit.objects.select_for_update().filter(is_active=True).order_by("-pk").first()
    if egs is None:
        raise ValidationError(_("No ZATCA e-invoicing unit is set up. Run: python manage.py zatca_demo_setup"))

    icv, pih = egs.last_icv + 1, egs.last_hash or FIRST_PIH
    doc_uuid = uuid.uuid4()
    with identity(egs.environment):
        root = build_invoice(inv, uuid=str(doc_uuid), icv=icv, pih=pih)
    result = signing.sign_invoice(root, egs.private_key_pem, egs.certificate_pem,
                                  simplified=inv.invoice_type == Invoice.Type.SIMPLIFIED)
    doc = ZatcaDocument.objects.create(
        invoice=inv, egs=egs, uuid=doc_uuid, icv=icv, previous_hash=pih, invoice_hash=result.invoice_hash,
        xml=result.xml.decode("utf-8"), qr=result.qr,
    )
    egs.last_icv, egs.last_hash = icv, result.invoice_hash
    egs.save(update_fields=["last_icv", "last_hash"])
    return doc


def local_check(doc: ZatcaDocument) -> list[str]:
    return signing.verify(doc.xml.encode("utf-8"), doc.egs.certificate_pem)


def _cleared_copy(result: api.Result) -> tuple[str, str]:
    """ZATCA returns the cleared invoice with its own stamp and QR; keep it and print its QR."""
    xml = base64.b64decode(result.data.get("clearedInvoice") or "").decode("utf-8")
    if not xml:
        return "", ""
    qr = etree.fromstring(xml.encode("utf-8")).xpath(
        "cac:AdditionalDocumentReference[cbc:ID='QR']/cac:Attachment/cbc:EmbeddedDocumentBinaryObject", namespaces=NS)
    return xml, qr[0].text if qr else ""


@transaction.atomic
def submit(doc: ZatcaDocument, transport=None) -> ZatcaDocument:
    """Report a simplified invoice or clear a standard one. A rejection is recorded; a failed call
    (network, authentication) leaves the document unsent so it can be tried again."""
    doc = ZatcaDocument.objects.select_for_update().select_related("egs", "invoice").get(pk=doc.pk)
    if doc.status != ZatcaDocument.Status.GENERATED:
        raise ValidationError(_("This document has already been sent to ZATCA."))
    egs = doc.egs
    if not egs.is_onboarded:
        raise ValidationError(_("This invoice was signed by a unit that is not onboarded with ZATCA (demo), "
                                "so it cannot be sent."))
    simplified = doc.invoice.invoice_type == Invoice.Type.SIMPLIFIED
    document = dict(invoice_hash=doc.invoice_hash, uuid=str(doc.uuid), xml=doc.xml.encode("utf-8"))
    try:
        client = client_for(egs.environment, transport)
        result = (client.report if simplified else client.clear)(egs.production_credentials, **document)
        if result.status == 303:                    # clearance switched off by ZATCA: report instead
            simplified, result = True, client.report(egs.production_credentials, **document)
    except api.ZatcaApiError as exc:
        raise ValidationError(_("Could not send to ZATCA: %(error)s") % {"error": exc}) from exc
    doc.response, doc.submitted_at = result.data, timezone.now()
    if not result.ok:
        doc.status = ZatcaDocument.Status.REJECTED
    elif simplified:
        doc.status = ZatcaDocument.Status.REPORTED
    else:
        doc.status = ZatcaDocument.Status.CLEARED
        doc.cleared_xml, cleared_qr = _cleared_copy(result)
        doc.qr = cleared_qr or doc.qr
    doc.save()
    return doc


REPORTING_DEADLINE = dt.timedelta(hours=24)        # simplified documents (BR-KSA-98)


def pending_invoices():
    """Issued since the active unit was onboarded and not yet sent (no XML yet, or signed but unsent)."""
    egs = active_unit()
    if egs is None or not egs.is_onboarded:
        return Invoice.objects.none()
    return Invoice.objects.filter(status=Invoice.Status.ISSUED, issued_at__gte=egs.onboarded_at).filter(
        Q(zatca_document__isnull=True) | Q(zatca_document__status=ZatcaDocument.Status.GENERATED))


def pending_summary() -> dict | None:
    pending = pending_invoices()
    count = pending.count()
    if not count:
        return None
    overdue = pending.filter(invoice_type=Invoice.Type.SIMPLIFIED,
                             issued_at__lt=timezone.now() - REPORTING_DEADLINE).count()
    return {"count": count, "overdue": overdue}
