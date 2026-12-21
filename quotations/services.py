"""Quotation workflow: draft -> sent -> accepted or rejected, then one job, contract or draft invoice."""

import datetime as dt

from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone
from django.utils.translation import gettext as _

from invoicing.models import Invoice, InvoiceLine
from invoicing.services import payment_terms_days, recalculate
from jobs.models import Job
from quotations.models import Quotation
from service_contracts.models import ServiceContract

S = Quotation.Status


def _lock(quotation: Quotation, *allowed: str) -> Quotation:
    """The current quotation, locked; refused unless its status is one of `allowed`."""
    quotation = Quotation.objects.select_for_update().get(pk=quotation.pk)
    if quotation.status not in allowed:
        raise ValidationError(_("This is not possible for a quotation that is %(status)s.")
                              % {"status": quotation.get_status_display()})
    return quotation


def _not_outdated(quotation: Quotation) -> None:
    if quotation.is_outdated:
        raise ValidationError(_("This quotation has expired: give it a new date first."))


def _set(quotation: Quotation, status: str, reason: str = "") -> Quotation:
    quotation.status, quotation.reject_reason = status, reason
    quotation.save()
    return quotation


@transaction.atomic
def send(quotation: Quotation) -> Quotation:
    """Marks it as given to the customer. The system itself sends nothing."""
    quotation = recalculate(_lock(quotation, S.DRAFT))
    if quotation.total <= 0:
        raise ValidationError(_("Add at least one line with a price first."))
    _not_outdated(quotation)
    return _set(quotation, S.SENT)


@transaction.atomic
def accept(quotation: Quotation) -> Quotation:
    quotation = _lock(quotation, S.SENT)
    _not_outdated(quotation)
    return _set(quotation, S.ACCEPTED)


@transaction.atomic
def reject(quotation: Quotation, reason: str) -> Quotation:
    quotation = _lock(quotation, S.SENT)
    reason = (reason or "").strip()
    if not reason:
        raise ValidationError(_("Give the reason for the rejection."))
    return _set(quotation, S.REJECTED, reason)


def _unused(quotation: Quotation) -> None:
    if quotation.result:
        raise ValidationError(_("This quotation is already used for %(what)s.") % {"what": quotation.result})


@transaction.atomic
def revise(quotation: Quotation) -> Quotation:
    """Back to draft under the same number, to change the price or the dates. The history keeps the old state."""
    quotation = _lock(quotation, S.SENT, S.ACCEPTED, S.REJECTED)
    _unused(quotation)
    return _set(quotation, S.DRAFT)


# --- what an accepted quotation becomes --------------------------------------------------------

def check_usable(quotation: Quotation, *, standard_vat_only: bool = False, work_only: bool = False) -> None:
    if quotation.status != S.ACCEPTED:
        raise ValidationError(_("The quotation must be accepted first."))
    _unused(quotation)
    if work_only and quotation.is_contract:
        raise ValidationError(_("This quotation is for a service contract: create the contract instead."))
    if standard_vat_only and quotation.lines.exclude(vat_rate=15).exists():
        raise ValidationError(_("Jobs and contracts are billed with 15% VAT, but this quotation has a 0% line. "
                                "Create the invoice directly."))


def _take(quotation: Quotation, **kwargs) -> Quotation:
    quotation = Quotation.objects.select_for_update().get(pk=quotation.pk)
    check_usable(quotation, **kwargs)
    return quotation


@transaction.atomic
def create_job(quotation: Quotation, user) -> Job:
    quotation = _take(quotation, standard_vat_only=True, work_only=True)
    work = [f"- {line.description}: {line.quantity.normalize():f} {line.get_unit_display()}"
            for line in quotation.lines.all()]
    quotation.job = Job.objects.create(
        customer=quotation.customer, service_type=quotation.service_type, title=quotation.title,
        description="\n".join([_("Quotation %(no)s") % {"no": quotation.number}, *work]),
        site_address=quotation.site_address, quoted_amount=quotation.subtotal, created_by=user)
    quotation.save()
    return quotation.job


@transaction.atomic
def create_invoice(quotation: Quotation, user) -> Invoice:
    """A draft with the same lines. It is never issued here: issuing sends it to ZATCA."""
    quotation = _take(quotation, work_only=True)
    today = timezone.localdate()
    invoice = Invoice.objects.create(
        customer=quotation.customer, issue_date=today, due_date=today + dt.timedelta(days=payment_terms_days()),
        notes=_("Quotation %(no)s") % {"no": quotation.number}, created_by=user)
    for line in quotation.lines.all():
        InvoiceLine.objects.create(
            invoice=invoice, description=line.description, unit=line.unit, quantity=line.quantity,
            unit_price=line.unit_price, discount=line.discount, vat_rate=line.vat_rate)
    quotation.invoice = recalculate(invoice)
    quotation.save()
    return invoice


@transaction.atomic
def link_contract(quotation: Quotation, contract: ServiceContract) -> None:
    quotation = _take(quotation, standard_vat_only=True)
    quotation.contract = contract
    quotation.save()
