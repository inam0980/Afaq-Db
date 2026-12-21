"""Service contract pages: the form with its payment rows, lists, actions and permissions."""

import datetime as dt
import json
import shutil
import subprocess
from decimal import Decimal as D
from pathlib import Path

import pytest
from django.urls import reverse
from django.utils import timezone

from customers.tests.factories import BusinessCustomerFactory, CustomerFactory
from invoicing.models import Invoice
from jobs.models import Job
from service_contracts import services
from service_contracts.models import ServiceContract
from service_contracts.periods import spread
from service_contracts.tests.factories import contract_with

pytestmark = pytest.mark.django_db
ROOT = Path(__file__).resolve().parents[2]
LIST, CREATE, VISITS = (reverse(f"service_contracts:{n}") for n in ("list", "create", "visits"))


def today():
    return timezone.localdate()


def url(name, obj):
    return reverse(f"service_contracts:{name}", args=[obj.pk])


@pytest.fixture
def staff(client_with_perms):
    return client_with_perms("view_servicecontract", "add_servicecontract", "change_servicecontract", "add_job",
                             "view_job", "add_invoice", "view_invoice", "view_customer")


def rows(prefix, items, initial=0):
    out = {f"{prefix}-TOTAL_FORMS": len(items), f"{prefix}-INITIAL_FORMS": initial,
           f"{prefix}-MIN_NUM_FORMS": 0, f"{prefix}-MAX_NUM_FORMS": 1000}
    for i, item in enumerate(items):
        out |= {f"{prefix}-{i}-{k}": v for k, v in item.items()}
    return out


def header(customer, visits="10", **overrides):
    return {"customer": customer.pk, "title": "Tower AC", "start_date": "2026-01-01", "duration_months": "60",
            "total": "500", "site_address": "", "notes": "", **overrides} | rows(
        "services", [{"service_type": "ac", "start_date": "2026-01-01", "visits": visits}])


def pay(amount, due="2026-01-01", **extra):
    return {"due_date": due, "amount": amount, **extra}


# --- create -------------------------------------------------------------------------------

def test_create_with_the_clients_example(staff):
    """Five years, 500 in total, paid 200/100/100/50/50."""
    amounts = ["200", "100", "100", "50", "50"]
    response = staff.post(CREATE, header(BusinessCustomerFactory()) | rows(
        "payments", [pay(a, f"{2026 + i}-01-01") for i, a in enumerate(amounts)]))
    contract = ServiceContract.objects.get()
    assert response.status_code == 302 and response.url == contract.get_absolute_url()
    assert contract.end_date == dt.date(2030, 12, 31) and contract.created_by.username == "custom_user"
    assert [p.amount for p in contract.payments.all()] == [D(a) for a in amounts]
    assert contract.visits.count() == 10


@pytest.mark.parametrize("amounts", [["200", "100"], ["400", "200"], []])
def test_payments_must_add_up_to_the_total(staff, amounts):
    response = staff.post(CREATE, header(CustomerFactory()) | rows("payments", [pay(a) for a in amounts]))
    assert response.status_code == 200 and not ServiceContract.objects.exists()
    assert "500.00" in str(response.context["payments"].non_form_errors())


def test_removed_payment_rows_do_not_count(staff):
    response = staff.post(CREATE, header(CustomerFactory()) | rows(
        "payments", [pay("500"), pay("999", DELETE="on"), pay("", DELETE="on")]))
    assert response.status_code == 302
    assert [p.amount for p in ServiceContract.objects.get().payments.all()] == [D("500")]


def test_payment_of_zero_is_refused(staff):
    response = staff.post(CREATE, header(CustomerFactory()) | rows("payments", [pay("500"), pay("0")]))
    assert response.status_code == 200 and not ServiceContract.objects.exists()


def test_defaults_on_a_new_contract(staff):
    customer = BusinessCustomerFactory(cr_number="1010101010", unified_number="7010101010")
    response = staff.get(CREATE, {"customer": customer.pk})
    form = response.context["form"]
    assert form["duration_months"].value() == 12
    assert response.context["services"].initial == [{"start_date": today(), "visits": 4}]
    assert form["start_date"].value() == today() and form["customer"].value() == str(customer.pk)
    values = dict(response.context["customer_details"][customer.pk])
    assert "1010101010" in values.values() and "7010101010" in values.values()      # filled in from the customer
    html = response.content.decode()
    assert 'name="payments-__prefix__-amount"' in html and "js/contract-form.js" in html


def test_visits_must_be_one_to_a_few_hundred(staff):
    customer = CustomerFactory()
    payment = rows("payments", [pay("500")])
    for count in ("367", "-1", "0"):
        assert staff.post(CREATE, header(customer, visits=count) | payment).status_code == 200
    assert staff.post(CREATE, header(customer, visits="366") | payment).status_code == 302
    assert ServiceContract.objects.get().visits.count() == 366


def test_inactive_customers_are_not_offered(staff):
    gone = CustomerFactory(is_active=False)
    assert gone not in staff.get(CREATE).context["form"].fields["customer"].queryset


# --- edit -----------------------------------------------------------------------------------

def edit_data(contract, payments=None, visits=None, **overrides):
    data = {"customer": contract.customer_id, "title": contract.title, "start_date": contract.start_date.isoformat(), "duration_months": contract.duration_months,
            "total": contract.total, "site_address": "", "notes": "", **overrides}
    if payments is None:
        payments = [{"id": p.pk, "due_date": p.due_date.isoformat(), "amount": p.amount}
                    for p in contract.payments.all()]
    if visits is None:
        visits = [{"id": v.pk, "planned_date": v.planned_date.isoformat(), "service_type": v.service_type,
                   "note": v.note} for v in contract.visits.all()]
    visits = [{"service_type": "ac"} | v for v in visits]
    return (data | rows("payments", payments, sum("id" in p for p in payments))
            | rows("visits", visits, sum("id" in v for v in visits)) | rows("services", []))


def test_edit_changes_dates_and_rows(staff):
    contract = contract_with(visits=2, payments=("300", "200"), start_date=dt.date(2026, 1, 1))
    v1, v2 = contract.visits.all()
    p1, p2 = contract.payments.all()
    response = staff.post(url("update", contract), edit_data(
        contract, title="New title", total="450",
        payments=[{"id": p1.pk, "due_date": "2026-02-01", "amount": "250"}, {"id": p2.pk, "due_date": "2026-03-01",
                                                                             "amount": "200", "DELETE": "on"},
                  pay("200", "2026-06-01")],
        visits=[{"id": v1.pk, "planned_date": "2026-03-05", "note": "Filters"},
                {"id": v2.pk, "planned_date": "2026-07-01", "note": "", "DELETE": "on"},
                {"planned_date": "2026-12-31", "note": ""}]))
    assert response.status_code == 302
    contract.refresh_from_db()
    assert (contract.title, contract.total) == ("New title", D("450.00"))
    assert [(p.amount, p.due_date.month) for p in contract.payments.all()] == [(D("250"), 2), (D("200"), 6)]
    assert [(v.planned_date, v.note) for v in contract.visits.all()] == [
        (dt.date(2026, 3, 5), "Filters"), (dt.date(2026, 12, 31), "")]


@pytest.mark.parametrize("day", ["2025-12-31", "2027-01-01"])
def test_visit_outside_the_period_is_refused(staff, day):
    contract = contract_with(visits=1, payments=("100",), start_date=dt.date(2026, 1, 1))
    response = staff.post(url("update", contract), edit_data(
        contract, visits=[{"id": contract.visits.get().pk, "planned_date": day, "note": ""}]))
    assert response.status_code == 200 and "planned_date" in response.context["visits"].errors[0]


def test_shorter_period_must_still_hold_its_visits(staff):
    contract = contract_with(visits=2, payments=("100",), start_date=dt.date(2026, 1, 1))
    assert staff.post(url("update", contract), edit_data(contract, duration_months="3")).status_code == 200
    contract.refresh_from_db()
    assert contract.duration_months == 12


def test_invoiced_payment_and_visit_with_a_job_are_locked(staff, admin_user):
    contract = contract_with(visits=1, payments=("100",), start_date=dt.date(2026, 1, 1))
    visit, payment = contract.visits.get(), contract.payments.get()
    services.create_job(visit, admin_user)
    services.create_invoice(payment, admin_user)
    other = CustomerFactory()
    response = staff.post(url("update", contract), edit_data(
        contract, customer=other.pk,
        payments=[{"id": payment.pk, "due_date": "2026-05-05", "amount": "1", "DELETE": "on"}],
        visits=[{"id": visit.pk, "planned_date": "2026-05-05", "note": "", "DELETE": "on"}]))
    assert response.status_code == 302
    contract.refresh_from_db()
    assert contract.customer != other
    assert list(contract.payments.all()) == [payment] and list(contract.visits.all()) == [visit]
    assert contract.payments.get().due_date == payment.due_date
    assert contract.visits.get().planned_date == visit.planned_date


def test_locked_rows_do_not_block_other_changes(staff, admin_user):
    contract = contract_with(visits=1, payments=("100", "50"), start_date=dt.date(2026, 1, 1))
    services.create_job(contract.visits.get(), admin_user)
    first, second = contract.payments.all()
    services.create_invoice(first, admin_user)
    response = staff.post(url("update", contract), edit_data(contract, title="Changed", total="170", payments=[
        {"id": first.pk}, {"id": second.pk, "due_date": "2026-06-01", "amount": "70"}]))
    assert response.status_code == 302
    contract.refresh_from_db()
    assert (contract.title, contract.total) == ("Changed", D("170.00"))


def test_cancelled_contract_cannot_be_edited(staff):
    contract = contract_with(payments=("100",))
    services.cancel(contract, "x")
    assert staff.get(url("update", contract), follow=True).redirect_chain[-1][0] == contract.get_absolute_url()
    staff.post(url("update", contract), edit_data(contract, title="Hacked"))
    contract.refresh_from_db()
    assert contract.title != "Hacked"


# --- pages ------------------------------------------------------------------------------------------

def test_detail_shows_customer_visits_and_payments(staff, admin_user):
    contract = contract_with(visits=3, payments=("300", "200"), customer=BusinessCustomerFactory(
        cr_number="1010101010", unified_number="7010101010"))
    services.complete_visit(contract.visits.first(), today())
    html = staff.get(contract.get_absolute_url()).content.decode()
    for text in (contract.number, contract.customer.name_ar, "1010101010", "7010101010", "575.00", "300.00",
                 "1 / 3", url("extend", contract), url("renew", contract), url("cancel", contract)):
        assert str(text) in html, text


def test_list_filters_and_search(staff):
    active = contract_with(title="Tower AC", start_date=today())
    old = contract_with(title="Old villa", start_date=today() - dt.timedelta(days=800))
    assert list(staff.get(LIST).context["contracts"]) == [old, active] or set(
        staff.get(LIST).context["contracts"]) == {old, active}
    assert list(staff.get(LIST, {"state": "expired"}).context["contracts"]) == [old]
    assert list(staff.get(LIST, {"q": "tower"}).context["contracts"]) == [active]


def test_visits_page(staff):
    contract = contract_with(visits=2, start_date=today() - dt.timedelta(days=3))
    late, later = contract.visits.all()
    assert list(staff.get(VISITS).context["visits"]) == [late, later]
    assert list(staff.get(VISITS, {"status": "overdue"}).context["visits"]) == [late]
    services.complete_visit(late, today())
    assert list(staff.get(VISITS).context["visits"]) == [later]            # open visits by default
    assert list(staff.get(VISITS, {"status": "completed"}).context["visits"]) == [late]
    assert set(staff.get(VISITS, {"status": "all"}).context["visits"]) == {late, later}


def test_visits_page_hides_open_visits_of_cancelled_contracts(staff):
    services.cancel(contract_with(visits=1), "x")
    assert not staff.get(VISITS).context["visits"]


def test_customer_and_job_pages_link_to_the_contract(staff, admin_user):
    contract = contract_with(visits=1)
    job = services.create_job(contract.visits.get(), admin_user)
    assert contract.get_absolute_url() in staff.get(contract.customer.get_absolute_url()).content.decode()
    assert contract.get_absolute_url() in staff.get(job.get_absolute_url()).content.decode()


# --- actions ------------------------------------------------------------------------------------------

def test_actions_from_the_contract_page(staff):
    contract = contract_with(visits=2, payments=("100",), start_date=dt.date(2026, 1, 1))
    first, second = contract.visits.all()
    assert staff.post(url("visit_job", first)).url == Job.objects.get().get_absolute_url()
    staff.post(url("visit_complete", second), {"date": today().isoformat()})
    second.refresh_from_db()
    assert second.status == "completed"
    staff.post(url("visit_reopen", second))
    second.refresh_from_db()
    assert second.status == "pending"
    assert staff.post(url("payment_invoice", contract.payments.get())).url == Invoice.objects.get().get_absolute_url()
    staff.post(url("extend", contract), {"months": "6", "visits": "1", "amount": "50", "due_date": "2027-01-01"})
    contract.refresh_from_db()
    assert (contract.duration_months, contract.total, contract.visits.count()) == (18, D("150.00"), 3)
    response = staff.post(url("renew", contract))
    renewal = ServiceContract.objects.get(renewed_from=contract)
    assert response.url == url("update", renewal)                           # check it, change what is different
    staff.post(url("cancel", renewal), {"reason": "Customer left"})
    renewal.refresh_from_db()
    assert renewal.state == "cancelled"


def test_extra_amount_needs_a_due_date(staff):
    contract = contract_with(payments=("100",))
    response = staff.post(url("extend", contract), {"months": "6", "visits": "0", "amount": "50", "due_date": ""},
                          follow=True)
    contract.refresh_from_db()
    assert contract.duration_months == 12 and "due date" in response.content.decode().lower()


def test_errors_are_shown_not_raised(staff):
    contract = contract_with(visits=1, payments=("100",))
    visit, payment = contract.visits.get(), contract.payments.get()
    assert "Give a reason" in staff.post(url("cancel", contract), {"reason": ""}, follow=True).content.decode()
    assert "Not a valid date" in staff.post(url("visit_complete", visit), {"date": "x"}, follow=True).content.decode()
    services.cancel(contract, "x")
    for target in (url("visit_job", visit), url("payment_invoice", payment), url("renew", contract)):
        assert "cancelled" in staff.post(target, follow=True).content.decode()


# --- permissions ------------------------------------------------------------------------------------------

def test_viewer_sees_but_cannot_change(client_with_perms):
    contract = contract_with(visits=1, payments=("100",))
    viewer = client_with_perms("view_servicecontract")
    html = viewer.get(contract.get_absolute_url()).content.decode()
    assert viewer.get(LIST).status_code == 200 and viewer.get(VISITS).status_code == 200
    visit, payment = contract.visits.get(), contract.payments.get()
    blocked = [url("extend", contract), url("renew", contract), url("cancel", contract), url("visit_job", visit),
               url("visit_complete", visit), url("visit_reopen", visit), url("payment_invoice", payment)]
    for target in blocked:
        assert viewer.post(target).status_code == 403, target
        assert target not in html, target
    assert viewer.get(CREATE).status_code == 403 and viewer.get(url("update", contract)).status_code == 403


def test_job_and_invoice_need_their_own_permission(client_with_perms):
    contract = contract_with(visits=1, payments=("100",))
    editor = client_with_perms("view_servicecontract", "change_servicecontract")
    assert editor.post(url("visit_job", contract.visits.get())).status_code == 403
    assert editor.post(url("payment_invoice", contract.payments.get())).status_code == 403


def test_pages_need_permission_and_login(no_perm_client, client):
    contract = contract_with()
    for target in (LIST, VISITS, contract.get_absolute_url()):
        assert no_perm_client.get(target).status_code == 403
    assert LIST not in no_perm_client.get(reverse("home")).content.decode()
    client.logout()
    assert client.get(LIST).status_code == 302


def test_actions_refuse_get(staff):
    contract = contract_with(visits=1, payments=("100",))
    visit, payment = contract.visits.get(), contract.payments.get()
    for target in (url("extend", contract), url("renew", contract), url("cancel", contract), url("visit_job", visit),
                   url("visit_complete", visit), url("visit_reopen", visit), url("payment_invoice", payment)):
        assert staff.get(target).status_code == 405, target


def test_sidebar_marks_the_section(staff):
    html = staff.get(LIST).content.decode()
    assert f'<a href="{LIST}" aria-current="page">' in html


# --- browser helpers (static/js/contract-form.js) -------------------------------------------------------------

@pytest.mark.skipif(not shutil.which("node"), reason="Node.js is not installed")
def test_browser_split_matches_the_server():
    cases = [("500", 3, "2026-01-01", 12), ("100.01", 4, "2026-01-31", 12), ("500", 5, "2026-01-01", 60),
             ("1000", 1, "2028-02-29", 24), ("10", 7, "2026-08-31", 6)]
    script = ("const c = require(process.argv[1]); const cases = JSON.parse(process.argv[2]);"
              "console.log(JSON.stringify(cases.map(([t, n, s, m]) => c.splitPayments(t, n, s, m))));")
    out = subprocess.run(["node", "-e", script, str(ROOT / "static/js/contract-form.js"), json.dumps(cases)],
                         capture_output=True, text=True, timeout=30, check=True).stdout
    for (total, n, start, months), got in zip(cases, json.loads(out), strict=True):
        assert sum(D(p["amount"]) for p in got) == D(total) and len(got) == n
        amounts = [D(p["amount"]) for p in got]
        assert max(amounts) - min(amounts) <= D("0.01")
        assert [p["due_date"] for p in got] == [
            d.isoformat() for d in spread(dt.date.fromisoformat(start), months, n)]
