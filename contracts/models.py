"""Work contracts (the paper agreement that goes with the electronic Qiwa contract).

A contract holds its own copy of the person's details: it can be written for a
candidate who is not in the employee list yet, and it must not change when the
employee record does. The wording comes from ContractClause (edited in admin)
and is frozen into `clauses` when the contract is approved."""

import datetime as dt

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator
from django.db import models
from django.db.models import Q
from django.urls import reverse
from django.utils import timezone
from django.utils.translation import gettext_lazy as _
from simple_history.models import HistoricalRecords

from core.money import money
from expenses.validators import validate_receipt_file
from hr.constants import NATIONALITY_CHOICES, SAUDI
from hr.models import Employee
from hr.validators import validate_id_number
from payroll.models import ZERO, money_field


class ContractClause(models.Model):
    class Section(models.TextChoices):          # printed in this order
        SERVICE = "service", _("Service (work)")
        DUTIES = "duties", _("Duties (obligations)")
        DURATION = "duration", _("Duration of the agreement")
        SALARY = "salary", _("Salary and benefits")
        HOURS = "hours", _("Working hours")
        LEAVES = "leaves", _("Leaves")
        TERMINATION = "termination", _("End of the agreement")
        GENERAL = "general", _("General provisions")

    section = models.CharField(_("section"), max_length=20, choices=Section.choices)
    order = models.PositiveSmallIntegerField(_("order"), default=0)
    text_en = models.TextField(_("text (English)"), help_text=_(
        "You can use: {position_en} {position_ar} {start} {end} {probation} {basic} {housing} {transport} "
        "{other} {total}"))
    text_ar = models.TextField(_("text (Arabic)"))
    is_active = models.BooleanField(_("in use"), default=True)

    history = HistoricalRecords()

    class Meta:
        ordering = ["section", "order", "pk"]
        verbose_name = _("contract clause")
        verbose_name_plural = _("contract clauses")

    def __str__(self):
        return f"{self.get_section_display()} {self.order}: {self.text_en[:60]}"


class ContractQuerySet(models.QuerySet):
    def search(self, query: str):
        qs = self
        for term in (query or "").split():
            qs = qs.filter(Q(number__icontains=term) | Q(name_en__icontains=term) | Q(name_ar__icontains=term)
                           | Q(id_number__icontains=term) | Q(passport_no__icontains=term)
                           | Q(position_en__icontains=term))
        return qs

    def ending_within(self, days: int):
        today = timezone.localdate()
        return self.filter(status=Contract.Status.APPROVED,
                           end_date__range=(today, today + dt.timedelta(days=days))).order_by("end_date")


class Contract(models.Model):
    class Status(models.TextChoices):
        DRAFT = "draft", _("Draft")
        PENDING = "pending", _("Pending approval")
        APPROVED = "approved", _("Approved")
        REJECTED = "rejected", _("Rejected")
        CANCELLED = "cancelled", _("Cancelled")

    number = models.CharField(_("contract no."), max_length=20, unique=True, null=True, editable=False)
    employee = models.ForeignKey(Employee, on_delete=models.PROTECT, related_name="contracts", null=True, blank=True,
                                 verbose_name=_("employee"),
                                 help_text=_("Leave empty for a person who is not in the system yet."))
    # Second party
    name_en = models.CharField(_("full name (English)"), max_length=200)
    name_ar = models.CharField(_("full name (Arabic)"), max_length=200)
    nationality = models.CharField(_("nationality"), max_length=2, choices=NATIONALITY_CHOICES, default=SAUDI)
    date_of_birth = models.DateField(_("date of birth"))
    id_number = models.CharField(_("national ID / iqama no."), max_length=10, blank=True,
                                 validators=[validate_id_number])
    id_expiry = models.DateField(_("ID / iqama expiry"), null=True, blank=True)
    id_issue_city = models.CharField(_("ID issued in (city)"), max_length=100, blank=True)
    passport_no = models.CharField(_("passport no."), max_length=20, blank=True)
    address = models.CharField(_("address"), max_length=250, blank=True)
    permanent_address = models.CharField(_("permanent address"), max_length=250, blank=True)
    home_phone = models.CharField(_("home telephone"), max_length=30, blank=True)
    mobile = models.CharField(_("mobile"), max_length=30, blank=True)
    email = models.EmailField(_("email"), blank=True)
    has_relative = models.BooleanField(_("has a relative working here"), default=False)
    relative_details = models.CharField(_("relative's name and job"), max_length=200, blank=True)
    # Job and pay
    position_en = models.CharField(_("position (English)"), max_length=100)
    position_ar = models.CharField(_("position (Arabic)"), max_length=100)
    start_date = models.DateField(_("start date"))
    end_date = models.DateField(_("end date"), null=True, blank=True)
    probation_days = models.PositiveSmallIntegerField(_("probation (days)"), default=90,
                                                      validators=[MaxValueValidator(180)])
    basic = money_field(_("basic salary"), min_value=money("0.01"))
    housing = money_field(_("housing allowance"), default=ZERO)
    transport = money_field(_("transport allowance"), default=ZERO)
    other = money_field(_("other allowances"), default=ZERO)
    extra_terms_en = models.TextField(_("additional terms (English)"), blank=True)
    extra_terms_ar = models.TextField(_("additional terms (Arabic)"), blank=True)
    remarks = models.TextField(_("internal remarks"), blank=True, help_text=_("Not printed on the contract."))
    # Workflow
    status = models.CharField(_("status"), max_length=20, choices=Status.choices, default=Status.DRAFT, editable=False)
    clauses = models.JSONField(null=True, blank=True, editable=False)
    issued_on = models.DateField(_("issued on"), null=True, blank=True, editable=False)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+", editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    submitted_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+",
                                     null=True, blank=True, editable=False)
    submitted_at = models.DateTimeField(null=True, blank=True, editable=False)
    decided_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+",
                                   null=True, blank=True, editable=False)
    decided_at = models.DateTimeField(null=True, blank=True, editable=False)
    decision_note = models.CharField(_("decision note"), max_length=200, blank=True, editable=False)

    history = HistoricalRecords()
    objects = ContractQuerySet.as_manager()

    class Meta:
        ordering = ["-pk"]
        permissions = [("approve_contract", "Can approve, reject or cancel work contracts")]
        verbose_name = _("work contract")
        verbose_name_plural = _("work contracts")

    def __str__(self):
        return f"{self.number} - {self.name_en}"

    def get_absolute_url(self):
        return reverse("contracts:detail", args=[self.pk])

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if not self.number:
            self.number = f"CON-{self.pk:05d}"
            super().save(update_fields=["number"])

    def clean(self):
        errors = {}
        saudi = self.nationality == SAUDI
        if self.id_number and not self.id_number.startswith("1" if saudi else "2"):
            errors["id_number"] = (_("Saudi nationals must have a National ID starting with 1.") if saudi else
                                   _("Non-Saudi employees must have an Iqama number starting with 2."))
        if not self.id_number and not self.passport_no:
            errors["passport_no"] = _("Enter an ID / iqama number or a passport number.")
        if self.end_date is None and not saudi:
            errors["end_date"] = _("A contract with a non-Saudi must have an end date.")
        if self.start_date:
            if self.end_date and self.end_date <= self.start_date:
                errors["end_date"] = _("The end date must be after the start date.")
            if self.date_of_birth and self.date_of_birth >= self.start_date:
                errors["date_of_birth"] = _("Date of birth must be before the start date.")
        if self.has_relative and not self.relative_details.strip():
            errors["relative_details"] = _("Enter the relative's name and job.")
        if errors:
            raise ValidationError(errors)

    @property
    def total(self):
        return self.basic + self.housing + self.transport + self.other

    @property
    def is_editable(self) -> bool:
        return self.status in (self.Status.DRAFT, self.Status.REJECTED)


class ContractAttachment(models.Model):
    contract = models.ForeignKey(Contract, on_delete=models.PROTECT, related_name="attachments")
    file = models.FileField(_("file"), upload_to="contracts/%Y/%m/", validators=[validate_receipt_file])
    uploaded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["pk"]
        verbose_name = _("contract attachment")
        verbose_name_plural = _("contract attachments")

    def __str__(self):
        return self.file.name.rsplit("/", 1)[-1]
