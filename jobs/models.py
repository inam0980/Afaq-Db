from decimal import Decimal

from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import connection, models
from django.db.models import Q
from django.urls import reverse
from django.utils.translation import get_language
from django.utils.translation import gettext_lazy as _
from simple_history.models import HistoricalRecords

from core.codes import unique_code
from core.money import money
from customers.models import Customer
from hr.models import Employee

JOB_NO_SEQUENCE = "jobs_job_no_seq"


class ServiceTypeQuerySet(models.QuerySet):
    def usable(self, current=None):
        """The services to offer on a form: the active ones, plus the one already chosen (hidden since)."""
        shown = Q(is_active=True)
        if current:
            shown |= Q(code=current)
        return self.filter(shown)


class ServiceType(models.Model):
    """A kind of work the company does (AC maintenance, plumbing ...). The users keep this list on the Lists
    page. Jobs, visits and quotations store the code, which never changes; the names can."""

    code = models.CharField(_("code"), max_length=20, unique=True, editable=False)
    name_en = models.CharField(_("name (English)"), max_length=100, unique=True)
    name_ar = models.CharField(_("name (Arabic)"), max_length=100)
    is_active = models.BooleanField(
        _("active"), default=True, help_text=_("A hidden service stays on old records but is not offered any more."))
    position = models.PositiveSmallIntegerField(_("order in lists"), default=100, editable=False)

    objects = ServiceTypeQuerySet.as_manager()
    history = HistoricalRecords()

    class Meta:
        ordering = ["position", "name_en"]
        verbose_name = _("service")
        verbose_name_plural = _("services")

    def __str__(self):
        if (get_language() or "").startswith("ar") and self.name_ar:
            return self.name_ar
        return self.name_en

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = unique_code(ServiceType, self.name_en, fallback="service")
        super().save(*args, **kwargs)


class JobQuerySet(models.QuerySet):
    def open(self):
        return self.filter(status__in=Job.OPEN_STATUSES)

    def search(self, query: str):
        qs = self
        for term in (query or "").split():
            qs = qs.filter(
                Q(number__icontains=term)
                | Q(title__icontains=term)
                | Q(customer__name__icontains=term)
                | Q(customer__name_ar__icontains=term)
                | Q(site_address__icontains=term)
            )
        return qs


class Job(models.Model):
    class Status(models.TextChoices):
        NEW = "new", _("New")
        SCHEDULED = "scheduled", _("Scheduled")
        IN_PROGRESS = "in_progress", _("In progress")
        COMPLETED = "completed", _("Completed")
        CANCELLED = "cancelled", _("Cancelled")

    class Priority(models.TextChoices):
        NORMAL = "normal", _("Normal")
        URGENT = "urgent", _("Urgent")

    OPEN_STATUSES = (Status.NEW, Status.SCHEDULED, Status.IN_PROGRESS)
    FINAL_STATUSES = (Status.COMPLETED, Status.CANCELLED)
    TRANSITIONS = {
        Status.NEW: (Status.SCHEDULED, Status.IN_PROGRESS, Status.CANCELLED),
        Status.SCHEDULED: (Status.IN_PROGRESS, Status.CANCELLED),
        Status.IN_PROGRESS: (Status.COMPLETED, Status.CANCELLED),
        Status.COMPLETED: (),
        Status.CANCELLED: (),
    }

    number = models.CharField(_("job no."), max_length=20, unique=True, editable=False, blank=True)
    customer = models.ForeignKey(
        Customer, on_delete=models.PROTECT, related_name="jobs", verbose_name=_("customer")
    )
    service_type = models.ForeignKey(
        ServiceType, to_field="code", db_column="service_type", on_delete=models.PROTECT, related_name="+",
        verbose_name=_("service"))
    title = models.CharField(_("title"), max_length=150)
    description = models.TextField(_("description"), blank=True)
    site_address = models.CharField(
        _("site address"), max_length=255, blank=True,
        help_text=_("Leave empty to use the customer's address."),
    )
    priority = models.CharField(_("priority"), max_length=10, choices=Priority.choices, default=Priority.NORMAL)
    status = models.CharField(_("status"), max_length=20, choices=Status.choices, default=Status.NEW)
    scheduled_date = models.DateField(_("scheduled date"), null=True, blank=True)
    technicians = models.ManyToManyField(
        Employee, related_name="jobs", blank=True, verbose_name=_("technicians")
    )
    quoted_amount = models.DecimalField(
        _("quoted amount (excl. VAT)"), max_digits=12, decimal_places=2, null=True, blank=True,
        validators=[MinValueValidator(Decimal("0"))],
    )
    cancel_reason = models.CharField(_("cancel reason"), max_length=300, blank=True)

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+", verbose_name=_("created by")
    )
    created_at = models.DateTimeField(auto_now_add=True)
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    history = HistoricalRecords()
    objects = JobQuerySet.as_manager()

    class Meta:
        ordering = ["-created_at", "-number"]
        permissions = [("view_job_costing", "Can see job costs, profit and labour rates")]
        verbose_name = _("job")
        verbose_name_plural = _("jobs")

    def __str__(self):
        return f"{self.number} - {self.title}"

    def get_absolute_url(self):
        return reverse("jobs:detail", args=[self.pk])

    @property
    def location(self) -> str:
        return self.site_address or self.customer.address_line

    @property
    def is_editable(self) -> bool:
        return self.status not in self.FINAL_STATUSES

    @property
    def next_statuses(self):
        return self.TRANSITIONS.get(self.status, ())

    def save(self, *args, **kwargs):
        if not self.number:
            self.number = self._next_number()
        super().save(*args, **kwargs)

    @staticmethod
    def _next_number() -> str:
        with connection.cursor() as cursor:
            cursor.execute("SELECT nextval(%s)", [JOB_NO_SEQUENCE])
            (value,) = cursor.fetchone()
        return f"JOB-{value:05d}"


class JobMaterial(models.Model):
    """Parts and consumables used on a job (cost, excl. VAT)."""

    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name="materials", verbose_name=_("job"))
    description = models.CharField(_("description"), max_length=150)
    quantity = models.DecimalField(
        _("quantity"), max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))]
    )
    unit_cost = models.DecimalField(
        _("unit cost"), max_digits=12, decimal_places=2, validators=[MinValueValidator(Decimal("0"))]
    )
    total = models.DecimalField(_("total"), max_digits=12, decimal_places=2, editable=False, default=Decimal("0"))
    added_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+")
    added_at = models.DateTimeField(auto_now_add=True)

    history = HistoricalRecords()

    class Meta:
        ordering = ["added_at"]
        verbose_name = _("job material")
        verbose_name_plural = _("job materials")

    def __str__(self):
        return f"{self.job.number}: {self.description}"

    def save(self, *args, **kwargs):
        self.total = money(self.quantity * self.unit_cost)
        super().save(*args, **kwargs)


class LabourEntry(models.Model):
    """Hours a technician worked on a job. The hourly cost is frozen at entry
    time so later salary changes never rewrite past job costs."""

    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name="labour", verbose_name=_("job"))
    employee = models.ForeignKey(
        Employee, on_delete=models.PROTECT, related_name="labour_entries", verbose_name=_("technician")
    )
    date = models.DateField(_("date"))
    hours = models.DecimalField(
        _("hours"), max_digits=5, decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01")), MaxValueValidator(Decimal("24"))],
    )
    hourly_cost = models.DecimalField(max_digits=10, decimal_places=2, editable=False)
    cost = models.DecimalField(max_digits=12, decimal_places=2, editable=False)
    note = models.CharField(_("note"), max_length=200, blank=True)
    added_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+")
    added_at = models.DateTimeField(auto_now_add=True)

    history = HistoricalRecords()

    class Meta:
        ordering = ["date", "added_at"]
        verbose_name = _("labour entry")
        verbose_name_plural = _("labour entries")

    def __str__(self):
        return f"{self.job.number}: {self.employee.full_name} {self.hours}h"
