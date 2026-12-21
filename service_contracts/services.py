"""Everything that happens to a service contract after it is written: visits, invoices, extend, renew, cancel."""

import datetime as dt
from decimal import Decimal

from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone
from django.utils.translation import gettext as _

from invoicing.models import Invoice, InvoiceLine
from invoicing.services import payment_terms_days, recalculate
from jobs.models import Job
from jobs.services import change_status
from service_contracts.models import VAT_RATE, ContractPayment, ServiceContract, Visit
from service_contracts.periods import ONE_DAY, add_months, spread, whole_months

ZERO = Decimal("0")


def _lock(contract: ServiceContract) -> ServiceContract:
    """The current contract, locked, so two users cannot bill or schedule the same thing twice."""
    contract = ServiceContract.objects.select_for_update().get(pk=contract.pk)
    if contract.is_cancelled:
        raise ValidationError(_("This contract is cancelled."))
    return contract


def _position(item, siblings) -> str:
    """"2/4": the second of four."""
    keys = list(siblings.values_list("pk", flat=True))
    return f"{keys.index(item.pk) + 1}/{len(keys)}"


def _code(service) -> str | None:
    """A service from a form (ServiceType) or from code (its code): the code."""
    return getattr(service, "code", service) or None


def plan_service(contract: ServiceContract, service_type, first: dt.date, count: int) -> None:
    """`count` visits of one service (a ServiceType or its code), spread evenly from its first date to the
    end of the contract."""
    if not contract.start_date <= first <= contract.end_date:
        raise ValidationError(_("This date is outside the contract period (%(start)s to %(end)s).")
                              % {"start": contract.start_date, "end": contract.end_date})
    months = max(whole_months(first, contract.end_date + ONE_DAY), 1)
    for day in spread(first, months, count):
        Visit.objects.create(contract=contract, service_type_id=_code(service_type),
                             planned_date=min(day, contract.end_date))


# --- visits ---------------------------------------------------------------------------------

@transaction.atomic
def create_job(visit: Visit, user) -> Job:
    contract = _lock(visit.contract)
    visit = Visit.objects.get(pk=visit.pk)
    if visit.status != Visit.Status.PENDING:
        raise ValidationError(_("This visit already has a job or is completed."))
    position = _position(visit, contract.visits)
    suffix = f" ({position})"
    details = _("Visit %(position)s of service contract %(no)s.") % {"position": position, "no": contract.number}
    job = Job.objects.create(
        customer=contract.customer, service_type_id=visit.service_type_id,
        title=contract.title[:Job._meta.get_field("title").max_length - len(suffix)] + suffix,
        description="\n".join(p for p in (details, visit.note) if p), site_address=contract.site_address,
        scheduled_date=visit.planned_date, created_by=user,
    )                                                  # no quoted amount: the contract's payments are billed instead
    job = change_status(job, Job.Status.SCHEDULED)
    visit.job = job
    visit.save()
    return job


@transaction.atomic
def complete_visit(visit: Visit, day: dt.date) -> None:
    _lock(visit.contract)
    visit = Visit.objects.get(pk=visit.pk)
    if visit.status == Visit.Status.SCHEDULED:
        raise ValidationError(_("This visit has an open job: complete the job instead."))
    if visit.status == Visit.Status.COMPLETED:
        raise ValidationError(_("This visit is already completed."))
    if day > timezone.localdate():
        raise ValidationError(_("A visit cannot be completed in the future."))
    visit.completed_on = day
    visit.save()


@transaction.atomic
def reopen_visit(visit: Visit) -> None:
    """Undo a visit ticked off by hand by mistake."""
    _lock(visit.contract)
    visit = Visit.objects.get(pk=visit.pk)
    if visit.completed_on is None:
        raise ValidationError(_("Only a visit completed by hand can be reopened."))
    visit.completed_on = None
    visit.save()


# --- payments ---------------------------------------------------------------------------------

@transaction.atomic
def create_invoice(payment: ContractPayment, user) -> Invoice:
    """A draft invoice for one payment. It is never issued here: issuing sends it to ZATCA."""
    contract = _lock(payment.contract)
    payment = ContractPayment.objects.get(pk=payment.pk)
    if payment.invoice_id:
        raise ValidationError(_("This payment already has an invoice."))
    today = timezone.localdate()
    invoice = Invoice.objects.create(
        customer=contract.customer, issue_date=today, due_date=today + dt.timedelta(days=payment_terms_days()),
        created_by=user)
    text = _("Service contract %(no)s, payment %(position)s: %(title)s") % {
        "no": contract.number, "position": _position(payment, contract.payments), "title": contract.title}
    InvoiceLine.objects.create(
        invoice=invoice, description=text[:InvoiceLine._meta.get_field("description").max_length],
        unit=InvoiceLine.Unit.SRV, quantity=Decimal("1"), unit_price=payment.amount, vat_rate=VAT_RATE)
    payment.invoice = invoice
    payment.save()
    return recalculate(invoice)


# --- the contract's life ------------------------------------------------------------------------

@transaction.atomic
def extend(contract: ServiceContract, *, months: int, visits: int = 0, amount: Decimal = ZERO,
           due_date: dt.date | None = None, service_type=None) -> ServiceContract:
    """Make the same contract longer, with more visits (of the first service unless another is given)
    and one more payment if agreed."""
    contract = _lock(contract)
    if ServiceContract.objects.filter(renewed_from=contract).exists():
        raise ValidationError(_("This contract is already renewed: extend the new one instead."))
    if months < 1:
        raise ValidationError(_("Extend by at least one month."))
    if amount and not due_date:
        raise ValidationError(_("Give the due date of the extra payment."))
    added_from = add_months(contract.start_date, contract.duration_months)
    service_type = _code(service_type) or contract.first_service_type
    if visits and not service_type:
        raise ValidationError(_("Choose the service of the extra visits."))
    contract.duration_months += months
    contract.total += amount
    contract.full_clean()
    contract.save()
    for day in spread(added_from, months, visits):
        Visit.objects.create(contract=contract, service_type_id=service_type, planned_date=day)
    if amount:
        ContractPayment.objects.create(contract=contract, due_date=due_date, amount=amount)
    return contract


@transaction.atomic
def renew(contract: ServiceContract, user) -> ServiceContract:
    """A new contract for the next period, with the same terms, services, number of visits and payments."""
    old = _lock(contract)
    if ServiceContract.objects.filter(renewed_from=old).exists():
        raise ValidationError(_("This contract is already renewed."))
    months = old.duration_months
    new = ServiceContract(
        customer=old.customer, title=old.title, site_address=old.site_address,
        start_date=add_months(old.start_date, months), duration_months=months, total=old.total, notes=old.notes,
        renewed_from=old, created_by=user)
    new.save()
    for row in old.service_plan():
        plan_service(new, row["service_type"], add_months(row["first"], months), row["count"])
    for payment in old.payments.all():
        ContractPayment.objects.create(contract=new, due_date=add_months(payment.due_date, months),
                                       amount=payment.amount)
    return new


@transaction.atomic
def cancel(contract: ServiceContract, reason: str) -> ServiceContract:
    contract = _lock(contract)
    contract.cancel_reason = (reason or "").strip()
    if not contract.cancel_reason:
        raise ValidationError(_("Give a reason for cancelling."))
    contract.cancelled_at = timezone.now()
    contract.save()
    return contract
