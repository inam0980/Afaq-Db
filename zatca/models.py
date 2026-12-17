"""The e-invoice generation unit (EGS) and the signed documents it produced.

The EGS private key is stored encrypted with a key derived from SECRET_KEY
(Security standard §2.2.1 req. 8: protect the signing key). Changing
SECRET_KEY therefore makes the key unreadable — onboard a new unit then.
"""

import base64
import hashlib
import re

from cryptography.fernet import Fernet, InvalidToken
from django.conf import settings
from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

from invoicing.models import Invoice
from zatca.api import Credentials


def _fernet() -> Fernet:
    digest = hashlib.sha256(f"zatca-egs-key:{settings.SECRET_KEY}".encode()).digest()
    return Fernet(base64.urlsafe_b64encode(digest))


def encrypt(text: str) -> str:
    return _fernet().encrypt(text.encode()).decode("ascii")


def decrypt(token: str) -> str:
    try:
        return _fernet().decrypt(token.encode("ascii")).decode()
    except InvalidToken as exc:
        raise ValueError("Cannot decrypt the ZATCA signing key: SECRET_KEY has changed since onboarding.") from exc


class EgsUnit(models.Model):
    class Environment(models.TextChoices):
        DEMO = "demo", _("Demo")
        SANDBOX = "sandbox", _("Developer sandbox")
        SIMULATION = "simulation", _("Simulation")
        PRODUCTION = "production", _("Production")

    name = models.CharField(_("name"), max_length=100)
    environment = models.CharField(_("environment"), max_length=20, choices=Environment.choices)
    private_key = models.TextField(editable=False)               # encrypted PEM
    certificate = models.TextField(_("certificate (PEM)"))
    last_icv = models.PositiveIntegerField(_("last invoice counter"), default=0)
    last_hash = models.CharField(_("last invoice hash"), max_length=88, blank=True)
    is_active = models.BooleanField(_("in use"), default=True)
    # Onboarding results. Tokens are the CSIDs (certificates); secrets are stored encrypted like the key.
    compliance_request_id = models.CharField(_("compliance request ID"), max_length=100, blank=True)
    compliance_token = models.TextField(blank=True, editable=False)
    compliance_secret = models.TextField(blank=True, editable=False)
    production_token = models.TextField(blank=True, editable=False)
    production_secret = models.TextField(blank=True, editable=False)
    onboarded_at = models.DateTimeField(_("onboarded at"), null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("ZATCA e-invoicing unit")
        verbose_name_plural = _("ZATCA e-invoicing units")

    def __str__(self):
        return f"{self.name} ({self.get_environment_display()})"

    @property
    def private_key_pem(self) -> str:
        return decrypt(self.private_key)

    @private_key_pem.setter
    def private_key_pem(self, pem: str):
        self.private_key = encrypt(pem)

    @property
    def certificate_pem(self) -> str:
        return self.certificate

    @property
    def is_demo(self) -> bool:
        return self.environment == self.Environment.DEMO

    @property
    def is_onboarded(self) -> bool:
        return bool(self.production_token)

    def set_compliance(self, token: str, secret: str):
        self.compliance_token, self.compliance_secret = token, encrypt(secret)

    def set_production(self, token: str, secret: str):
        self.production_token, self.production_secret = token, encrypt(secret)

    @property
    def compliance_credentials(self) -> Credentials | None:
        return Credentials(self.compliance_token, decrypt(self.compliance_secret)) if self.compliance_token else None

    @property
    def production_credentials(self) -> Credentials | None:
        return Credentials(self.production_token, decrypt(self.production_secret)) if self.production_token else None


class ZatcaDocument(models.Model):
    class Status(models.TextChoices):
        GENERATED = "generated", _("Signed, not sent")
        CLEARED = "cleared", _("Cleared by ZATCA")
        REPORTED = "reported", _("Reported to ZATCA")
        REJECTED = "rejected", _("Rejected by ZATCA")

    invoice = models.OneToOneField(Invoice, on_delete=models.PROTECT, related_name="zatca_document")
    egs = models.ForeignKey(EgsUnit, on_delete=models.PROTECT, related_name="documents")
    uuid = models.UUIDField(unique=True)
    icv = models.PositiveIntegerField(_("invoice counter (ICV)"))
    previous_hash = models.CharField(_("previous invoice hash"), max_length=88)
    invoice_hash = models.CharField(_("invoice hash"), max_length=88)
    xml = models.TextField()
    qr = models.TextField()
    status = models.CharField(_("status"), max_length=20, choices=Status.choices, default=Status.GENERATED)
    response = models.JSONField(null=True, blank=True)
    cleared_xml = models.TextField(blank=True)                   # standard invoices: the copy stamped by ZATCA
    submitted_at = models.DateTimeField(_("sent to ZATCA at"), null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-icv"]
        constraints = [models.UniqueConstraint(fields=["egs", "icv"], name="uniq_icv_per_egs")]
        verbose_name = _("ZATCA document")
        verbose_name_plural = _("ZATCA documents")

    def __str__(self):
        return f"{self.invoice.number} · ICV {self.icv}"

    def _messages(self, key) -> list:
        return list(((self.response or {}).get("validationResults") or {}).get(key) or [])

    @property
    def errors(self) -> list:
        return self._messages("errorMessages")

    @property
    def warnings(self) -> list:
        return self._messages("warningMessages")

    @property
    def can_be_sent(self) -> bool:
        return self.status == self.Status.GENERATED and self.egs.is_onboarded

    @property
    def file_name(self) -> str:
        """XML standard §14: VAT_YYYYMMDDTHHMMSS_number.xml"""
        inv = self.invoice
        time = timezone.localtime(inv.issued_at).strftime("%H%M%S")
        number = re.sub(r"[^A-Za-z0-9]", "-", inv.number)
        return f"{settings.COMPANY_VAT_NUMBER}_{inv.issue_date:%Y%m%d}T{time}_{number}.xml"


class ZatcaRejection(models.Model):
    """An attempt ZATCA rejected, kept when the invoice is corrected and signed again (new UUID and counter)."""

    document = models.ForeignKey(ZatcaDocument, on_delete=models.PROTECT, related_name="rejections")
    egs = models.ForeignKey(EgsUnit, on_delete=models.PROTECT, related_name="rejections")
    uuid = models.UUIDField()
    icv = models.PositiveIntegerField(_("invoice counter (ICV)"))
    previous_hash = models.CharField(_("previous invoice hash"), max_length=88)
    invoice_hash = models.CharField(_("invoice hash"), max_length=88)
    xml = models.TextField()
    response = models.JSONField(null=True, blank=True)
    submitted_at = models.DateTimeField(_("sent to ZATCA at"), null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-icv"]
        verbose_name = _("rejected ZATCA attempt")
        verbose_name_plural = _("rejected ZATCA attempts")

    def __str__(self):
        return f"{self.document} · rejected ICV {self.icv}"

    @property
    def errors(self) -> list:
        return list(((self.response or {}).get("validationResults") or {}).get("errorMessages") or [])
