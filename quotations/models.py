"""Quotations: the price offered to a customer before the work. Never sent to ZATCA.

An accepted quotation becomes one thing: a job, a service contract or a draft invoice."""

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import connection, models
from django.db.models import Q
from django.urls import reverse
from django.utils import timezone
from django.utils.translation import gettext_lazy as _
from simple_history.models import HistoricalRecords

from customers.models import Customer
from invoicing.models import ZERO, Invoice, PricedLine
from jobs.models import Job, ServiceType
from service_contracts.models import MAX_MONTHS, MAX_VISITS, ServiceContract
from service_contracts.periods import period_end

QUOTATION_NO_SEQUENCE = "quotations_quotation_no_seq"
VALID_DAYS = 30


class State(models.TextChoices):
    """What the user sees: the stored status, and "expired" for an offer nobody answered in time."""

    DRAFT = "draft", _("Draft")
    SENT = "sent", _("Sent")
    ACCEPTED = "accepted", _("Accepted")
    REJECTED = "rejected", _("Rejected")
    EXPIRED = "expired", _("Expired")


class QuotationQuerySet(models.QuerySet):
    def in_state(self, state: str):
        today = timezone.localdate()
        if state == State.EXPIRED:
            return self.filter(status=Quotation.Status.SENT, valid_until__lt=today)
        if state == State.SENT:
            return self.filter(status=Quotation.Status.SENT, valid_until__gte=today)
        return self.filter(status=state)

    def search(self, query: str):
        qs = self
        for term in (query or "").split():
            qs = qs.filter(Q(number__icontains=term) | Q(title__icontains=term) | Q(customer__name__icontains=term)
                           | Q(customer__name_ar__icontains=term))
        return qs


def _amount(label):
    return models.DecimalField(label, max_digits=14, decimal_places=2, default=ZERO, editable=False)


def _result(to, label):
    return models.OneToOneField(to, on_delete=models.SET_NULL, null=True, blank=True, related_name="quotation",
                                editable=False, verbose_name=label)


class Quotation(models.Model):
    class Status(models.TextChoices):
        DRAFT = "draft", _("Draft")
        SENT = "sent", _("Sent")
        ACCEPTED = "accepted", _("Accepted")
        REJECTED = "rejected", _("Rejected")

    class Kind(models.TextChoices):
        WORK = "work", _("Job or invoice")
        CONTRACT = "contract", _("Service contract")

    number = models.CharField(_("quotation no."), max_length=20, unique=True, editable=False, blank=True)
    status = models.CharField(_("status"), max_length=10, choices=Status.choices, default=Status.DRAFT, editable=False)
    customer = models.ForeignKey(
        Customer, on_delete=models.PROTECT, related_name="quotations", verbose_name=_("customer"))
    title = models.CharField(_("title"), max_length=150)
    kind = models.CharField(_("quotation for"), max_length=10, choices=Kind.choices, default=Kind.WORK)
    service_type = models.ForeignKey(
        ServiceType, to_field="code", db_column="service_type", on_delete=models.PROTECT, related_name="+",
        verbose_name=_("service"), null=True, blank=True)
    duration_months = models.PositiveSmallIntegerField(
        _("contract duration (months)"), null=True, blank=True, default=12,
        validators=[MinValueValidator(1), MaxValueValidator(MAX_MONTHS)])
    issue_date = models.DateField(_("date"))
    valid_until = models.DateField(_("valid until"))
    site_address = models.CharField(
        _("site address"), max_length=255, blank=True, help_text=_("Leave empty to use the customer's address."))
    notes = models.TextField(_("terms and notes"), blank=True, help_text=_("Printed on the quotation."))
    reject_reason = models.CharField(_("reject reason"), max_length=300, blank=True, editable=False)

    subtotal = _amount(_("subtotal (excl. VAT)"))
    vat_amount = _amount(_("VAT"))
    total = _amount(_("total (incl. VAT)"))

    job = _result(Job, _("job"))
    contract = _result(ServiceContract, _("service contract"))
    invoice = _result(Invoice, _("invoice"))

    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+", editable=False)
    created_at = models.DateTimeField(auto_now_add=True)

    history = HistoricalRecords()
    objects = QuotationQuerySet.as_manager()

    class Meta:
        ordering = ["-pk"]
        verbose_name = _("quotation")
        verbose_name_plural = _("quotations")

    def __str__(self):
        return f"{self.number} - {self.title}"

    def get_absolute_url(self):
        return reverse("quotations:detail", args=[self.pk])

    def clean(self):
        if self.issue_date and self.valid_until and self.valid_until < self.issue_date:
            raise ValidationError({"valid_until": _("This is before the date of the quotation.")})

    def save(self, *args, **kwargs):
        if not self.number:
            with connection.cursor() as cursor:
                cursor.execute("SELECT nextval(%s)", [QUOTATION_NO_SEQUENCE])
                (value,) = cursor.fetchone()
            self.number = f"QT-{value:05d}"
        super().save(*args, **kwargs)

    @property
    def is_draft(self) -> bool:
        return self.status == self.Status.DRAFT

    @property
    def is_outdated(self) -> bool:
        return self.valid_until < timezone.localdate()

    @property
    def state(self) -> str:
        return State.EXPIRED if self.status == self.Status.SENT and self.is_outdated else State(self.status)

    @property
    def state_label(self) -> str:
        return State(self.state).label

    @property
    def is_contract(self) -> bool:
        return self.kind == self.Kind.CONTRACT

    @property
    def contract_start(self):
        """A contract quotation's period starts on its earliest service date."""
        return min((s.start_date for s in self.services.all()), default=None)

    @property
    def contract_end(self):
        start = self.contract_start
        return period_end(start, self.duration_months) if start and self.duration_months else None

    @property
    def result(self):
        """The job, contract or invoice made from it, if any."""
        return self.job or self.contract or self.invoice


class QuotationService(models.Model):
    """One service of a contract quotation: its first visit and the number of visits."""

    quotation = models.ForeignKey(Quotation, on_delete=models.CASCADE, related_name="services")
    service_type = models.ForeignKey(
        ServiceType, to_field="code", db_column="service_type", on_delete=models.PROTECT, related_name="+",
        verbose_name=_("service"))
    start_date = models.DateField(_("first visit"))
    visits = models.PositiveSmallIntegerField(
        _("number of visits"), validators=[MinValueValidator(1), MaxValueValidator(MAX_VISITS)])

    class Meta:
        ordering = ["pk"]
        verbose_name = _("quotation service")
        verbose_name_plural = _("quotation services")

    def __str__(self):
        return f"{self.service_type}: {self.visits}"


class QuotationLine(PricedLine):
    quotation = models.ForeignKey(Quotation, on_delete=models.CASCADE, related_name="lines")

    class Meta(PricedLine.Meta):
        abstract = False
        verbose_name = _("quotation line")
        verbose_name_plural = _("quotation lines")
