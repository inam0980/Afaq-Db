"""Service contracts with customers: a period, planned visits and a payment schedule.

Not to be confused with `contracts` (employees' work contracts). A visit is carried
out as a job; a payment is billed as an ordinary invoice, created as a draft."""

import datetime as dt
from decimal import Decimal

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import connection, models
from django.db.models import Q
from django.urls import reverse
from django.utils import timezone
from django.utils.translation import gettext_lazy as _
from simple_history.models import HistoricalRecords

from core.money import money
from customers.models import Customer
from invoicing.models import Invoice
from jobs.models import Job, ServiceType
from service_contracts.periods import period_end

CONTRACT_NO_SEQUENCE = "service_contracts_contract_no_seq"
ENDING_SOON_DAYS = 30
MAX_MONTHS = 120
MAX_VISITS = 366
VAT_RATE = Decimal("15")


class State(models.TextChoices):
    ACTIVE = "active", _("Active")
    ENDING = "ending", _("Ending soon")
    UPCOMING = "upcoming", _("Not started")
    EXPIRED = "expired", _("Expired")
    CANCELLED = "cancelled", _("Cancelled")


class ServiceContractQuerySet(models.QuerySet):
    def in_state(self, state: str):
        """Contracts in a state; "active" means in force, so it includes those ending soon."""
        today = timezone.localdate()
        if state == State.CANCELLED:
            return self.filter(cancelled_at__isnull=False)
        rules = {
            State.UPCOMING: Q(start_date__gt=today),
            State.ACTIVE: Q(start_date__lte=today, end_date__gte=today),
            State.ENDING: Q(start_date__lte=today,
                            end_date__range=(today, today + dt.timedelta(days=ENDING_SOON_DAYS))),
            State.EXPIRED: Q(end_date__lt=today),
        }
        return self.filter(rules[State(state)], cancelled_at__isnull=True)

    def search(self, query: str):
        qs = self
        for term in (query or "").split():
            qs = qs.filter(Q(number__icontains=term) | Q(title__icontains=term) | Q(customer__name__icontains=term)
                           | Q(customer__name_ar__icontains=term))
        return qs


class ServiceContract(models.Model):
    number = models.CharField(_("contract no."), max_length=20, unique=True, editable=False, blank=True)
    customer = models.ForeignKey(
        Customer, on_delete=models.PROTECT, related_name="service_contracts", verbose_name=_("customer"))
    title = models.CharField(_("title"), max_length=150)
    site_address = models.CharField(
        _("site address"), max_length=255, blank=True, help_text=_("Leave empty to use the customer's address."))
    start_date = models.DateField(_("start date"))
    duration_months = models.PositiveSmallIntegerField(
        _("duration (months)"), default=12, validators=[MinValueValidator(1), MaxValueValidator(MAX_MONTHS)])
    end_date = models.DateField(_("end date"), editable=False)
    total = models.DecimalField(
        _("contract total (before VAT)"), max_digits=12, decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))])
    notes = models.TextField(_("notes"), blank=True)
    renewed_from = models.OneToOneField(
        "self", on_delete=models.PROTECT, null=True, blank=True, related_name="renewal", editable=False,
        verbose_name=_("renewed from"))
    cancelled_at = models.DateTimeField(null=True, blank=True, editable=False)
    cancel_reason = models.CharField(_("cancel reason"), max_length=300, blank=True, editable=False)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+", editable=False)
    created_at = models.DateTimeField(auto_now_add=True)

    history = HistoricalRecords()
    objects = ServiceContractQuerySet.as_manager()

    class Meta:
        ordering = ["-pk"]
        verbose_name = _("service contract")
        verbose_name_plural = _("service contracts")

    def __str__(self):
        return f"{self.number} - {self.title}"

    def get_absolute_url(self):
        return reverse("service_contracts:detail", args=[self.pk])

    def clean(self):
        if self.customer_id and not self.customer.name_ar:
            raise ValidationError({"customer": _("Add the customer's Arabic name (Customers, Edit): invoices need it.")})

    def save(self, *args, **kwargs):
        if not self.number:
            with connection.cursor() as cursor:
                cursor.execute("SELECT nextval(%s)", [CONTRACT_NO_SEQUENCE])
                (value,) = cursor.fetchone()
            self.number = f"SC-{value:05d}"
        self.end_date = period_end(self.start_date, self.duration_months)
        super().save(*args, **kwargs)

    @property
    def is_cancelled(self) -> bool:
        return self.cancelled_at is not None

    @property
    def state(self) -> str:
        today = timezone.localdate()
        if self.is_cancelled:
            return State.CANCELLED
        if self.start_date > today:
            return State.UPCOMING
        if self.end_date < today:
            return State.EXPIRED
        return State.ENDING if self.end_date <= today + dt.timedelta(days=ENDING_SOON_DAYS) else State.ACTIVE

    @property
    def state_label(self) -> str:
        return State(self.state).label

    @property
    def vat(self) -> Decimal:
        return money(self.total * VAT_RATE / 100)

    @property
    def total_incl_vat(self) -> Decimal:
        return self.total + self.vat

    @property
    def invoiced(self) -> Decimal:
        """Before VAT; drafts do not count."""
        return sum((p.amount for p in self.payments.filter(invoice__status=Invoice.Status.ISSUED)), Decimal("0.00"))

    def service_plan(self) -> list[dict]:
        """Each service with its first visit, number of visits and how many are done, in date order."""
        plan = {}
        for visit in self.visits.select_related("service_type"):
            row = plan.setdefault(visit.service_type_id, {
                "service_type": visit.service_type_id, "label": str(visit.service_type),
                "first": visit.planned_date, "count": 0, "done": 0})
            row["count"] += 1
            row["done"] += visit.status == Visit.Status.COMPLETED
        return list(plan.values())

    @property
    def services_label(self) -> str:
        return ", ".join(row["label"] for row in self.service_plan())

    @property
    def first_service_type(self) -> str | None:
        """The code of the first visit's service; None before any visit."""
        first = self.visits.first()
        return first.service_type_id if first else None

    @property
    def visit_counts(self) -> dict:
        statuses = [v.status for v in self.visits.all()]
        return {s: statuses.count(s) for s in Visit.Status.values} | {"total": len(statuses)}


class VisitQuerySet(models.QuerySet):
    _RULES = {
        "completed": Q(completed_on__isnull=False) | Q(job__status=Job.Status.COMPLETED),
        "scheduled": Q(completed_on__isnull=True, job__status__in=Job.OPEN_STATUSES),
        "pending": Q(completed_on__isnull=True) & (Q(job__isnull=True) | Q(job__status=Job.Status.CANCELLED)),
    }

    def with_status(self, status: str):
        return self.filter(self._RULES[status])

    def current(self):
        """Leaves out what was still open when its contract was cancelled."""
        return self.filter(self._RULES["completed"] | Q(contract__cancelled_at__isnull=True))

    def overdue(self):
        return self.with_status("pending").filter(planned_date__lt=timezone.localdate(),
                                                  contract__cancelled_at__isnull=True)


class Visit(models.Model):
    """A planned visit. Its status is never stored: it follows the job, or the day it was ticked off by hand."""

    class Status(models.TextChoices):
        PENDING = "pending", _("Pending")
        SCHEDULED = "scheduled", _("Scheduled")
        COMPLETED = "completed", _("Completed")

    contract = models.ForeignKey(ServiceContract, on_delete=models.CASCADE, related_name="visits")
    service_type = models.ForeignKey(
        ServiceType, to_field="code", db_column="service_type", on_delete=models.PROTECT, related_name="+",
        verbose_name=_("service"))
    planned_date = models.DateField(_("planned date"))
    note = models.CharField(_("note"), max_length=200, blank=True)
    job = models.OneToOneField(
        Job, on_delete=models.SET_NULL, null=True, blank=True, related_name="contract_visit", editable=False,
        verbose_name=_("job"))
    completed_on = models.DateField(_("completed on"), null=True, blank=True, editable=False)

    history = HistoricalRecords()
    objects = VisitQuerySet.as_manager()

    class Meta:
        ordering = ["planned_date", "pk"]
        verbose_name = _("contract visit")
        verbose_name_plural = _("contract visits")

    def __str__(self):
        return f"{self.contract.number}: {self.planned_date}"

    @property
    def status(self) -> str:
        if self.completed_on or (self.job and self.job.status == Job.Status.COMPLETED):
            return self.Status.COMPLETED
        if self.job and self.job.status in Job.OPEN_STATUSES:
            return self.Status.SCHEDULED
        return self.Status.PENDING

    @property
    def status_label(self) -> str:
        return self.Status(self.status).label

    @property
    def is_locked(self) -> bool:
        """Scheduled or done: no longer moved or removed on the contract."""
        return self.status != self.Status.PENDING

    @property
    def done_on(self) -> dt.date | None:
        if self.completed_on:
            return self.completed_on
        if self.status == self.Status.COMPLETED and self.job.completed_at:
            return timezone.localdate(self.job.completed_at)
        return None

    @property
    def is_overdue(self) -> bool:
        return (self.status == self.Status.PENDING and self.planned_date < timezone.localdate()
                and not self.contract.is_cancelled)


class ContractPayment(models.Model):
    """One agreed payment (before VAT). It is billed by creating its invoice."""

    contract = models.ForeignKey(ServiceContract, on_delete=models.CASCADE, related_name="payments")
    due_date = models.DateField(_("due date"))
    amount = models.DecimalField(
        _("amount (before VAT)"), max_digits=12, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))])
    invoice = models.OneToOneField(
        Invoice, on_delete=models.SET_NULL, null=True, blank=True, related_name="contract_payment", editable=False,
        verbose_name=_("invoice"))

    history = HistoricalRecords()

    class Meta:
        ordering = ["due_date", "pk"]
        verbose_name = _("contract payment")
        verbose_name_plural = _("contract payments")

    def __str__(self):
        return f"{self.contract.number}: {self.amount:.2f}"

    @property
    def status(self) -> str:
        if self.invoice is None:
            return "open"
        if self.invoice.is_draft:
            return "draft"
        return "paid" if self.invoice.payment_status == "paid" else "invoiced"

    @property
    def is_locked(self) -> bool:
        return self.invoice_id is not None

    @property
    def is_due(self) -> bool:
        return (self.invoice_id is None and self.due_date <= timezone.localdate()
                and not self.contract.is_cancelled)
