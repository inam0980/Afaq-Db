"""Service contracts: periods, visits, payment schedule, extend, renew, cancel."""

import datetime as dt
from decimal import Decimal as D

import pytest
from django.core.exceptions import ValidationError
from django.utils import timezone

from customers.tests.factories import BusinessCustomerFactory, CustomerFactory
from invoicing.models import Invoice
from invoicing.services import issue, record_payment
from jobs.models import Job
from jobs.services import change_status
from service_contracts import services
from service_contracts.models import ContractPayment, ServiceContract, Visit
from service_contracts.periods import add_months, period_end, spread
from service_contracts.tests.factories import ServiceContractFactory, contract_with

pytestmark = pytest.mark.django_db
Day = dt.date


def today():
    return timezone.localdate()


# --- periods ------------------------------------------------------------------------------

@pytest.mark.parametrize("start,months,expected", [
    (Day(2026, 1, 15), 12, Day(2027, 1, 15)),
    (Day(2026, 1, 31), 1, Day(2026, 2, 28)),
    (Day(2028, 1, 31), 1, Day(2028, 2, 29)),
    (Day(2026, 12, 1), 1, Day(2027, 1, 1)),
    (Day(2026, 3, 10), 0, Day(2026, 3, 10)),
])
def test_add_months(start, months, expected):
    assert add_months(start, months) == expected


def test_period_ends_the_day_before():
    assert period_end(Day(2026, 1, 1), 12) == Day(2026, 12, 31)
    assert period_end(Day(2026, 1, 15), 6) == Day(2026, 7, 14)


def test_visits_are_spread_over_the_period():
    assert spread(Day(2026, 1, 1), 12, 4) == [Day(2026, 1, 1), Day(2026, 4, 1), Day(2026, 7, 1), Day(2026, 10, 1)]
    assert spread(Day(2026, 1, 1), 12, 12) == [Day(2026, m, 1) for m in range(1, 13)]
    assert spread(Day(2026, 1, 1), 12, 0) == []


@pytest.mark.parametrize("start", [Day(2026, 1, 31), Day(2026, 2, 1)])
@pytest.mark.parametrize("months,count", [(1, 3), (1, 60), (12, 5), (12, 24), (6, 7), (24, 366)])
def test_spread_dates_stay_inside_the_period_in_order(start, months, count):
    dates = spread(start, months, count)
    assert len(dates) == count and dates == sorted(dates)
    assert dates[0] == start and dates[-1] <= period_end(start, months)


# --- the contract ---------------------------------------------------------------------------

def test_default_period_is_12_months_and_the_end_is_calculated():
    contract = ServiceContractFactory(start_date=Day(2026, 1, 1))
    assert contract.duration_months == 12 and contract.end_date == Day(2026, 12, 31)
    contract.duration_months = 60
    contract.save()
    assert contract.end_date == Day(2030, 12, 31)


def test_contracts_are_numbered():
    first, second = ServiceContractFactory(), ServiceContractFactory()
    assert first.number.startswith("SC-") and int(second.number[3:]) == int(first.number[3:]) + 1
    number = first.number
    first.save()
    assert ServiceContract.objects.get(pk=first.pk).number == number
    assert str(first) == f"{first.number} - {first.title}"


@pytest.mark.parametrize("field,value", [("duration_months", 0), ("duration_months", 121), ("total", D("0"))])
def test_impossible_values_are_refused(field, value):
    contract = ServiceContractFactory.build(customer=CustomerFactory(), created_by=None)
    setattr(contract, field, value)
    with pytest.raises(ValidationError) as exc:
        contract.full_clean(exclude=["created_by"])
    assert field in exc.value.message_dict


def test_customer_needs_an_arabic_name():
    contract = ServiceContractFactory.build(customer=CustomerFactory(name_ar=""))
    with pytest.raises(ValidationError) as exc:
        contract.full_clean(exclude=["created_by"])
    assert "Arabic name" in exc.value.message_dict["customer"][0]


@pytest.mark.parametrize("start_in,months,state", [
    (10, 12, "upcoming"), (-30, 12, "active"), (-350, 12, "ending"), (-400, 12, "expired"), (0, 12, "active"),
])
def test_state_follows_the_dates(start_in, months, state):
    contract = ServiceContractFactory(start_date=today() + dt.timedelta(days=start_in), duration_months=months)
    assert contract.state == state
    for other in ("upcoming", "active", "ending", "expired", "cancelled"):
        # "active" lists every contract in force, so also the ones that end soon
        expected = other == state or (other == "active" and state == "ending")
        assert ServiceContract.objects.in_state(other).exists() is expected, other


def test_last_day_is_still_in_force():
    contract = ServiceContractFactory(start_date=add_months(today(), -12) + dt.timedelta(days=1))
    if contract.end_date == today():            # month lengths can move it by a day
        assert contract.state == "ending"
    ServiceContract.objects.filter(pk=contract.pk).update(end_date=today())
    contract.refresh_from_db()
    assert contract.state == "ending" and ServiceContract.objects.in_state("ending").exists()
    assert not ServiceContract.objects.in_state("expired").exists()


def test_search():
    contract = ServiceContractFactory(title="Tower AC", customer=CustomerFactory(name="Zahra", name_ar="زهرة"))
    ServiceContractFactory()
    for query in (contract.number, "tower", "zahra", "زهرة"):
        assert list(ServiceContract.objects.search(query)) == [contract], query


# --- visits ------------------------------------------------------------------------------------

def test_plan_visits():
    contract = ServiceContractFactory(start_date=Day(2026, 1, 1))
    services.plan_service(contract, "ac", Day(2026, 1, 1), 4)
    assert [v.planned_date.month for v in contract.visits.all()] == [1, 4, 7, 10]
    assert {v.status for v in contract.visits.all()} == {"pending"}


def test_visit_becomes_a_scheduled_job_without_a_price(admin_user):
    contract = contract_with(visits=2, title="Tower AC", site_address="Gate 3")
    second = contract.visits.all()[1]
    job = services.create_job(second, admin_user)
    assert (job.customer, job.service_type_id, job.site_address) == (contract.customer, second.service_type_id, "Gate 3")
    assert (job.status, job.scheduled_date) == (Job.Status.SCHEDULED, second.planned_date)
    assert job.quoted_amount is None                 # the contract's payments are invoiced, not the visit
    assert "Tower AC" in job.title and "2/2" in job.title and contract.number in job.description
    second.refresh_from_db()
    assert second.status == "scheduled" and second.job == job


def test_long_contract_titles_fit_in_the_job_title(admin_user):
    contract = contract_with(visits=1, title="x" * 150)
    assert services.create_job(contract.visits.get(), admin_user).title.endswith("1/1)")


def test_a_visit_gets_one_job(admin_user):
    visit = contract_with(visits=1).visits.get()
    services.create_job(visit, admin_user)
    with pytest.raises(ValidationError, match="already"):
        services.create_job(visit, admin_user)
    assert Job.objects.count() == 1


def test_cancelled_job_frees_the_visit(admin_user):
    visit = contract_with(visits=1).visits.get()
    change_status(services.create_job(visit, admin_user), "cancelled", reason="Customer away")
    visit.refresh_from_db()
    assert visit.status == "pending"
    services.create_job(visit, admin_user)
    visit.refresh_from_db()
    assert visit.status == "scheduled"


def test_visit_is_completed_with_its_job(admin_user):
    visit = contract_with(visits=1).visits.get()
    job = services.create_job(visit, admin_user)
    Job.objects.filter(pk=job.pk).update(status="completed", completed_at=timezone.now())
    visit.refresh_from_db()
    assert visit.status == "completed" and visit.done_on == today()


def test_visit_without_a_job_is_completed_by_hand():
    visit = contract_with(visits=1).visits.get()
    services.complete_visit(visit, today())
    visit.refresh_from_db()
    assert (visit.status, visit.done_on) == ("completed", today())
    services.reopen_visit(visit)
    visit.refresh_from_db()
    assert (visit.status, visit.done_on) == ("pending", None)


def test_visit_cannot_be_completed_in_the_future_or_twice():
    visit = contract_with(visits=1).visits.get()
    with pytest.raises(ValidationError, match="future"):
        services.complete_visit(visit, today() + dt.timedelta(days=1))
    services.complete_visit(visit, today())
    with pytest.raises(ValidationError):
        services.complete_visit(visit, today())


def test_visit_with_an_open_job_is_completed_through_the_job(admin_user):
    visit = contract_with(visits=1).visits.get()
    services.create_job(visit, admin_user)
    with pytest.raises(ValidationError, match="job"):
        services.complete_visit(visit, today())


def test_visit_lists_agree_with_each_visit(admin_user):
    contract = contract_with(visits=5)
    visits = list(contract.visits.all())
    services.complete_visit(visits[0], today())
    services.create_job(visits[1], admin_user)
    change_status(services.create_job(visits[2], admin_user), "cancelled", reason="x")
    done = services.create_job(visits[3], admin_user)
    Job.objects.filter(pk=done.pk).update(status="completed", completed_at=timezone.now())
    for status, expected in (("completed", [0, 3]), ("scheduled", [1]), ("pending", [2, 4])):
        found = set(Visit.objects.with_status(status))
        assert found == {visits[i] for i in expected}, status
        assert all(v.status == status for v in found)
    assert contract.visit_counts == {"completed": 2, "scheduled": 1, "pending": 2, "total": 5}


def test_overdue_visits():
    contract = contract_with(visits=1, start_date=today() - dt.timedelta(days=5))
    visit = contract.visits.get()
    assert visit.is_overdue and list(Visit.objects.overdue()) == [visit]
    services.complete_visit(visit, today())
    visit.refresh_from_db()
    assert not visit.is_overdue and not Visit.objects.overdue().exists()


def test_visits_of_a_cancelled_contract_are_not_overdue():
    contract = contract_with(visits=1, start_date=today() - dt.timedelta(days=5))
    contract = services.cancel(contract, "Customer left")
    assert not contract.visits.get().is_overdue and not Visit.objects.overdue().exists()


def test_visit_planned_today_is_not_overdue():
    contract = contract_with(visits=1, start_date=today())
    assert not contract.visits.get().is_overdue and not Visit.objects.overdue().exists()


# --- payments -------------------------------------------------------------------------------------

def test_payment_becomes_a_draft_invoice(admin_user):
    contract = contract_with(payments=("200", "100"), customer=BusinessCustomerFactory(), title="Tower AC")
    invoice = services.create_invoice(contract.payments.all()[1], admin_user)
    assert invoice.is_draft and invoice.number == ""            # a person checks it and issues it
    assert (invoice.customer, invoice.created_by) == (contract.customer, admin_user)
    assert (invoice.subtotal, invoice.vat_amount, invoice.total) == (D("100.00"), D("15.00"), D("115.00"))
    line = invoice.lines.get()
    assert line.unit == "SRV" and contract.number in line.description and "2/2" in line.description
    assert invoice.issue_date == today() and invoice.due_date >= today()
    assert not Invoice.objects.filter(status="issued").exists()


def test_a_payment_is_invoiced_once(admin_user):
    payment = contract_with(payments=("100",)).payments.get()
    services.create_invoice(payment, admin_user)
    with pytest.raises(ValidationError, match="already"):
        services.create_invoice(payment, admin_user)
    assert Invoice.objects.count() == 1


def test_deleting_the_draft_frees_the_payment(admin_user):
    payment = contract_with(payments=("100",)).payments.get()
    services.create_invoice(payment, admin_user).delete()
    payment.refresh_from_db()
    assert payment.status == "open"
    services.create_invoice(payment, admin_user)


def test_payment_status_follows_the_invoice(admin_user):
    payment = contract_with(payments=("100",)).payments.get()
    assert payment.status == "open"
    invoice = services.create_invoice(payment, admin_user)
    payment.refresh_from_db()
    assert payment.status == "draft"
    invoice = issue(invoice, admin_user)
    payment.refresh_from_db()
    assert payment.status == "invoiced"
    record_payment(invoice, admin_user, amount=D("115"), date=today(), method="bank")
    payment.refresh_from_db()
    assert payment.status == "paid"


def test_payment_is_due_from_its_date_until_it_is_invoiced(admin_user):
    contract = contract_with(payments=("100", "100"), start_date=today())
    now, later = contract.payments.all()
    assert now.is_due and not later.is_due
    services.create_invoice(now, admin_user)
    now.refresh_from_db()
    assert not now.is_due
    ContractPayment.objects.filter(pk=later.pk).update(due_date=today() - dt.timedelta(days=1))
    assert contract.payments.get(pk=later.pk).is_due
    services.cancel(contract, "x")
    assert not ContractPayment.objects.get(pk=later.pk).is_due


def test_a_contract_with_a_long_title_can_be_invoiced(admin_user):
    contract = contract_with(payments=("100",), title="x" * 150)
    assert services.create_invoice(contract.payments.get(), admin_user).lines.get().description


def test_invoiced_amounts(admin_user):
    contract = contract_with(payments=("200", "100", "100"))
    issue(services.create_invoice(contract.payments.first(), admin_user), admin_user)
    services.create_invoice(contract.payments.all()[1], admin_user)      # a draft is not invoiced yet
    assert contract.invoiced == D("200.00") and contract.total == D("400.00")
    assert contract.vat == D("60.00") and contract.total_incl_vat == D("460.00")


# --- extend, renew, cancel ---------------------------------------------------------------------------

def test_extend_moves_the_end_and_adds_visits_and_a_payment():
    contract = contract_with(visits=2, payments=("500",), start_date=Day(2026, 1, 1), duration_months=12)
    services.extend(contract, months=6, visits=2, amount=D("250"), due_date=Day(2027, 1, 1))
    contract.refresh_from_db()
    assert (contract.duration_months, contract.end_date) == (18, Day(2027, 6, 30))
    assert [v.planned_date for v in contract.visits.all()][2:] == [Day(2027, 1, 1), Day(2027, 4, 1)]
    assert contract.total == D("750.00")
    assert [(p.amount, p.due_date) for p in contract.payments.all()][-1] == (D("250.00"), Day(2027, 1, 1))


def test_extend_without_extra_amount_or_visits():
    contract = contract_with(visits=1, payments=("500",), duration_months=12)
    services.extend(contract, months=1)
    contract.refresh_from_db()
    assert contract.duration_months == 13 and contract.total == D("500.00")
    assert (contract.visits.count(), contract.payments.count()) == (1, 1)


def test_extension_limits():
    contract = contract_with(duration_months=12)
    with pytest.raises(ValidationError):
        services.extend(contract, months=109)
    with pytest.raises(ValidationError):
        services.extend(contract, months=0)
    contract.refresh_from_db()
    assert contract.duration_months == 12


def test_renew_copies_the_contract_to_the_next_period(admin_user):
    old = contract_with(visits=2, payments=("200", "300"), start_date=Day(2026, 1, 1), title="Tower AC",
                        site_address="Gate 3", notes="Filters included")
    services.complete_visit(old.visits.first(), today())
    new = services.renew(old, admin_user)
    assert new.renewed_from == old and new.number != old.number and new.created_by == admin_user
    assert (new.start_date, new.end_date) == (Day(2027, 1, 1), Day(2027, 12, 31))
    for field in ("customer", "title", "site_address", "notes", "total", "duration_months"):
        assert getattr(new, field) == getattr(old, field), field
    assert new.visits.count() == 2 and {v.status for v in new.visits.all()} == {"pending"}
    assert {v.service_type_id for v in new.visits.all()} == {"ac"}
    assert [p.amount for p in new.payments.all()] == [D("200.00"), D("300.00")]
    shifted = [add_months(p.due_date, 12) for p in old.payments.all()]
    assert [p.due_date for p in new.payments.all()] == shifted


def test_renewed_payments_are_not_invoiced_yet(admin_user):
    old = contract_with(payments=("200",))
    services.create_invoice(old.payments.get(), admin_user)
    assert services.renew(old, admin_user).payments.get().status == "open"


def test_a_contract_is_renewed_once(admin_user):
    contract = contract_with()
    services.renew(contract, admin_user)
    with pytest.raises(ValidationError, match="already"):
        services.renew(contract, admin_user)


def test_a_renewed_contract_is_not_extended_into_the_new_one(admin_user):
    contract = contract_with()
    services.renew(contract, admin_user)
    with pytest.raises(ValidationError, match="renewed"):
        services.extend(contract, months=1)


def test_cancel_needs_a_reason():
    contract = contract_with()
    with pytest.raises(ValidationError, match="reason"):
        services.cancel(contract, "  ")
    services.cancel(contract, " Customer left ")
    contract.refresh_from_db()
    assert (contract.state, contract.cancel_reason) == ("cancelled", "Customer left")
    assert ServiceContract.objects.in_state("cancelled").exists()
    assert not ServiceContract.objects.in_state("active").exists()


def test_nothing_more_happens_on_a_cancelled_contract(admin_user):
    contract = contract_with(visits=1, payments=("100",))
    services.cancel(contract, "Customer left")
    visit, payment = contract.visits.get(), contract.payments.get()
    for action in (
        lambda: services.create_job(visit, admin_user),
        lambda: services.complete_visit(visit, today()),
        lambda: services.create_invoice(payment, admin_user),
        lambda: services.extend(contract, months=1),
        lambda: services.renew(contract, admin_user),
        lambda: services.cancel(contract, "again"),
    ):
        with pytest.raises(ValidationError, match="cancelled"):
            action()
    assert not Job.objects.exists() and not Invoice.objects.exists()


def test_changes_are_kept_in_the_history(admin_user):
    contract = contract_with(visits=1, payments=("100",))
    services.extend(contract, months=1, visits=1, amount=D("10"), due_date=today())
    services.cancel(contract, "x")
    assert contract.history.count() >= 3
    assert Visit.history.count() == 2 and ContractPayment.history.count() == 2
