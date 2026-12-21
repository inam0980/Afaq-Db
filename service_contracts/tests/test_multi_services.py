"""One contract, several services: each with its own first date and number of visits (the client's sketch)."""

import datetime as dt

import pytest
from django.core.exceptions import ValidationError
from django.urls import reverse

from customers.tests.factories import BusinessCustomerFactory
from service_contracts import services
from service_contracts.models import ServiceContract, Visit
from service_contracts.tests.factories import ServiceContractFactory, contract_with

pytestmark = pytest.mark.django_db
Day = dt.date
CREATE = reverse("service_contracts:create")


def url(name, obj):
    return reverse(f"service_contracts:{name}", args=[obj.pk])


@pytest.fixture
def staff(client_with_perms):
    return client_with_perms("view_servicecontract", "add_servicecontract", "change_servicecontract", "add_job",
                             "view_job", "view_customer")


def rows(prefix, items, initial=0):
    out = {f"{prefix}-TOTAL_FORMS": len(items), f"{prefix}-INITIAL_FORMS": initial,
           f"{prefix}-MIN_NUM_FORMS": 0, f"{prefix}-MAX_NUM_FORMS": 1000}
    for i, item in enumerate(items):
        out |= {f"{prefix}-{i}-{k}": v for k, v in item.items()}
    return out


def service(kind, first, visits, **extra):
    return {"service_type": kind, "start_date": first, "visits": visits, **extra}


def new_contract(customer, services_rows, **overrides):
    return ({"customer": customer.pk, "title": "Tower", "start_date": "2027-01-01", "duration_months": "12",
             "total": "1200", "site_address": "", "notes": "", **overrides}
            | rows("payments", [{"due_date": "2027-01-01", "amount": "1200"}]) | rows("services", services_rows))


def by_service(contract):
    plan = {}
    for visit in contract.visits.all():
        plan.setdefault(visit.service_type_id, []).append(visit.planned_date)
    return plan


# --- planning ---------------------------------------------------------------------------------

def test_the_clients_sketch(staff):
    """Plumbing 4 visits from 1 Feb, electrical 6 from 2 Apr; cleaning was crossed out."""
    response = staff.post(CREATE, new_contract(BusinessCustomerFactory(), [
        service("plumbing", "2027-02-01", "4"), service("electrical", "2027-04-02", "6"),
        service("cleaning", "2027-05-04", "8", DELETE="on")]))
    contract = ServiceContract.objects.get()
    assert response.status_code == 302 and response.url == contract.get_absolute_url()
    plan = by_service(contract)
    assert set(plan) == {"plumbing", "electrical"}
    assert len(plan["plumbing"]) == 4 and len(plan["electrical"]) == 6
    assert plan["plumbing"][0] == Day(2027, 2, 1) and plan["electrical"][0] == Day(2027, 4, 2)
    assert all(Day(2027, 1, 1) <= day <= Day(2027, 12, 31) for days in plan.values() for day in days)


def test_visits_of_a_service_are_spread_from_its_date_to_the_end():
    contract = ServiceContractFactory(start_date=Day(2027, 1, 1))
    services.plan_service(contract, "plumbing", Day(2027, 7, 1), 2)
    services.plan_service(contract, "cleaning", Day(2027, 1, 1), 4)
    plan = by_service(contract)
    assert plan["plumbing"] == [Day(2027, 7, 1), Day(2027, 10, 1)]
    assert plan["cleaning"] == [Day(2027, 1, 1), Day(2027, 4, 1), Day(2027, 7, 1), Day(2027, 10, 1)]


def test_a_late_service_never_goes_past_the_end():
    contract = ServiceContractFactory(start_date=Day(2027, 1, 1))
    services.plan_service(contract, "plumbing", Day(2027, 12, 20), 3)
    assert all(Day(2027, 12, 20) <= day <= Day(2027, 12, 31) for day in by_service(contract)["plumbing"])


def test_a_service_date_must_be_inside_the_contract():
    contract = ServiceContractFactory(start_date=Day(2027, 1, 1))
    for day in (Day(2026, 12, 31), Day(2028, 1, 1)):
        with pytest.raises(ValidationError, match="period"):
            services.plan_service(contract, "plumbing", day, 1)
    assert not contract.visits.exists()


@pytest.mark.parametrize(("day", "visits"), [("2026-12-31", "1"), ("2028-01-01", "1"), ("2027-02-01", "0"),
                                             ("2027-02-01", "367"), ("", "1")])
def test_bad_service_rows_are_refused(staff, day, visits):
    response = staff.post(CREATE, new_contract(BusinessCustomerFactory(), [service("plumbing", day, visits)]))
    assert response.status_code == 200 and not ServiceContract.objects.exists()
    assert response.context["services"].errors[0]


def test_a_contract_needs_a_service(staff):
    response = staff.post(CREATE, new_contract(BusinessCustomerFactory(), [
        service("plumbing", "2027-02-01", "4", DELETE="on")]))
    assert response.status_code == 200 and not ServiceContract.objects.exists()
    assert response.context["services"].non_form_errors()


def test_the_offered_row_is_saved_even_if_left_as_it_is(staff):
    """The new form offers AC, the start date and 4 visits; saving it unchanged must not lose the row."""
    response = staff.post(CREATE, new_contract(BusinessCustomerFactory(), [service("ac", "2027-01-01", "4")]))
    assert response.status_code == 302
    assert by_service(ServiceContract.objects.get())["ac"][0] == Day(2027, 1, 1)


def test_an_added_row_left_empty_is_an_error(staff):
    response = staff.post(CREATE, new_contract(BusinessCustomerFactory(), [
        service("plumbing", "2027-02-01", "4"), service("ac", "", "")]))
    assert response.status_code == 200 and not ServiceContract.objects.exists()


def test_new_form_offers_one_service_row(staff):
    response = staff.get(CREATE)
    html = response.content.decode()
    assert response.context["services"].total_form_count() == 1
    assert 'name="services-__prefix__-service_type"' in html and "data-formset=\"services\"" in html


# --- after planning ------------------------------------------------------------------------------

def test_a_visit_becomes_a_job_of_its_own_service(admin_user):
    contract = ServiceContractFactory(start_date=Day(2027, 1, 1))
    services.plan_service(contract, "electrical", Day(2027, 1, 1), 1)
    services.plan_service(contract, "plumbing", Day(2027, 1, 1), 1)
    jobs = [services.create_job(visit, admin_user) for visit in contract.visits.order_by("pk")]
    assert [job.service_type_id for job in jobs] == ["electrical", "plumbing"]


def test_the_page_lists_each_service(staff):
    contract = ServiceContractFactory(start_date=Day(2027, 1, 1))
    services.plan_service(contract, "plumbing", Day(2027, 2, 1), 4)
    services.plan_service(contract, "electrical", Day(2027, 4, 2), 6)
    response = staff.get(contract.get_absolute_url())
    assert response.context["service_plan"] == [
        {"service_type": "plumbing", "label": "Plumbing", "first": Day(2027, 2, 1), "count": 4, "done": 0},
        {"service_type": "electrical", "label": "Electrical", "first": Day(2027, 4, 2), "count": 6, "done": 0}]
    html = response.content.decode()
    assert "Plumbing" in html and "Electrical" in html


def test_a_service_is_added_to_a_running_contract(staff):
    contract = contract_with(visits=2, payments=("500",), start_date=Day(2027, 1, 1))
    data = {"customer": contract.customer_id, "title": contract.title, "start_date": "2027-01-01",
            "duration_months": "12", "total": "500", "site_address": "", "notes": ""}
    payment = contract.payments.get()
    visits = [{"id": v.pk, "planned_date": v.planned_date.isoformat(), "note": "", "service_type": "electrical"}
              for v in contract.visits.all()]
    response = staff.post(url("update", contract), data
                          | rows("payments", [{"id": payment.pk, "due_date": "2027-01-01", "amount": "500"}], 1)
                          | rows("visits", visits, 2) | rows("services", [service("cleaning", "2027-06-01", "3")]))
    assert response.status_code == 302
    plan = by_service(contract)
    assert len(plan["electrical"]) == 2 and len(plan["cleaning"]) == 3 and "ac" not in plan


def test_edit_form_starts_with_no_new_service(staff):
    contract = contract_with(visits=1, payments=("500",))
    response = staff.get(url("update", contract))
    assert response.context["services"].total_form_count() == 0
    assert 'name="visits-0-service_type"' in response.content.decode()


def test_renewal_keeps_each_service_and_its_visits(admin_user):
    old = ServiceContractFactory(start_date=Day(2027, 1, 1))
    services.plan_service(old, "plumbing", Day(2027, 2, 1), 4)
    services.plan_service(old, "electrical", Day(2027, 4, 2), 2)
    plan = by_service(services.renew(old, admin_user))
    assert (len(plan["plumbing"]), len(plan["electrical"])) == (4, 2)
    assert (plan["plumbing"][0], plan["electrical"][0]) == (Day(2028, 2, 1), Day(2028, 4, 2))


def test_extra_visits_are_for_the_chosen_service():
    contract = ServiceContractFactory(start_date=Day(2027, 1, 1))
    services.plan_service(contract, "plumbing", Day(2027, 1, 1), 1)
    services.extend(contract, months=6, visits=2, service_type="cleaning")
    assert len(by_service(contract)["cleaning"]) == 2


def test_extra_visits_default_to_the_first_service():
    contract = ServiceContractFactory(start_date=Day(2027, 1, 1))
    services.plan_service(contract, "plumbing", Day(2027, 3, 1), 1)
    services.plan_service(contract, "cleaning", Day(2027, 1, 1), 1)
    services.extend(contract, months=6, visits=1)
    assert len(by_service(contract)["cleaning"]) == 2


def test_extend_form_offers_the_services(staff):
    contract = contract_with(visits=1, payments=("500",))
    form = staff.get(contract.get_absolute_url()).context["extend_form"]
    assert dict(form.fields["service_type"].choices)["cleaning"] and form["service_type"].value() == "ac"
    response = staff.post(url("extend", contract), {"months": "6", "visits": "1", "amount": "0", "due_date": "",
                                                     "service_type": "cleaning"})
    assert response.status_code == 302 and by_service(contract)["cleaning"]


def test_visit_keeps_its_service_in_the_history():
    contract = contract_with(visits=1)
    visit = contract.visits.get()
    visit.service_type_id = "painting"
    visit.save()
    assert [h.service_type_id for h in Visit.history.filter(id=visit.pk)] == ["painting", "ac"]


def test_visit_list_shows_the_service(staff):
    contract = ServiceContractFactory(start_date=Day(2027, 1, 1))
    services.plan_service(contract, "carpentry", Day(2027, 1, 1), 1)
    assert "<td>Carpentry</td>" in staff.get(reverse("service_contracts:visits")).content.decode()


# --- found by the break check -------------------------------------------------------------------

@pytest.mark.parametrize(("start", "stop", "months"), [
    (Day(2027, 2, 1), Day(2028, 1, 1), 11),
    (Day(2027, 1, 31), Day(2028, 1, 1), 11),          # 31 Jan + 12 months is past 1 Jan: only 11 fit
    (Day(2027, 3, 15), Day(2027, 4, 14), 0),
    (Day(2027, 3, 15), Day(2027, 4, 15), 1),
])
def test_whole_months_counts_only_full_months(start, stop, months):
    from service_contracts.periods import whole_months
    assert whole_months(start, stop) == months


def test_a_row_offered_by_the_page_counts_when_left_as_it_is():
    """Rows filled in for the user (e.g. from a quotation) are kept even if the posted form calls them extra rows."""
    from service_contracts.forms import ServiceRowFormSet
    offered = {"service_type": "plumbing", "start_date": Day(2027, 2, 1), "visits": 4}
    rows_ = ServiceRowFormSet(rows("services", [service("plumbing", "2027-02-01", "4")]), prefix="services",
                              initial=[offered])
    assert rows_.is_valid()
    assert [f.cleaned_data["service_type"].code for f in rows_.kept()] == ["plumbing"]


def test_the_page_script_runs_the_service_rows():
    """Add service / × only work when contract-form.js wires every services table (no browser in the tests)."""
    from pathlib import Path
    js = (Path(__file__).resolve().parents[2] / "static/js/contract-form.js").read_text(encoding="utf-8")
    assert 'for (const services of document.querySelectorAll("[data-formset=services]")) rowSet(services' in js


# --- services the users keep (Lists page) -------------------------------------------------------

def hide(code):
    from jobs.models import ServiceType
    ServiceType.objects.filter(code=code).update(is_active=False)


def test_extra_visits_need_a_service_when_there_is_none_yet():
    contract = ServiceContractFactory(start_date=Day(2027, 1, 1))
    with pytest.raises(ValidationError, match="service of the extra visits"):
        services.extend(contract, months=6, visits=2)
    services.extend(contract, months=6)                      # no visits: no service needed
    assert contract.visits.count() == 0


def test_a_new_service_from_the_list_can_be_planned(staff):
    from jobs.models import ServiceType
    ServiceType.objects.create(name_en="Pest control", name_ar="مكافحة الحشرات")
    response = staff.post(CREATE, new_contract(BusinessCustomerFactory(), [service("pest-control", "2027-01-01", "2")]))
    assert response.status_code == 302
    assert len(by_service(ServiceContract.objects.get())["pest-control"]) == 2


def test_a_hidden_service_is_not_offered_on_a_new_contract(staff):
    hide("painting")
    response = staff.post(CREATE, new_contract(BusinessCustomerFactory(), [service("painting", "2027-01-01", "2")]))
    assert response.status_code == 200 and not ServiceContract.objects.exists()
    assert "painting" not in [str(v) for v, _ in staff.get(CREATE).context["services"].empty_form.fields["service_type"].choices]


def test_a_row_offered_with_a_hidden_service_is_still_accepted():
    """A quotation made before the service was hidden still becomes its contract."""
    from service_contracts.forms import ServiceRowFormSet
    hide("painting")
    offered = {"service_type": "painting", "start_date": Day(2027, 2, 1), "visits": 2}
    rows_ = ServiceRowFormSet(rows("services", [service("painting", "2027-02-01", "2")], 1), prefix="services",
                              initial=[offered])
    assert rows_.is_valid(), rows_.errors


def test_visits_of_a_hidden_service_can_still_be_edited(staff):
    contract = contract_with(visits=2, payments=("500",), start_date=Day(2027, 1, 1), service_type="painting")
    hide("painting")
    data = {"customer": contract.customer_id, "title": contract.title, "start_date": "2027-01-01",
            "duration_months": "12", "total": "500", "site_address": "", "notes": "x"}
    visits = [{"id": v.pk, "planned_date": v.planned_date.isoformat(), "note": "gate 3", "service_type": "painting"}
              for v in contract.visits.all()]
    response = staff.post(url("update", contract), data
                          | rows("payments", [{"id": contract.payments.get().pk, "due_date": "2027-01-01",
                                               "amount": "500"}], 1)
                          | rows("visits", visits, 2) | rows("services", []))
    assert response.status_code == 302
    assert set(contract.visits.values_list("note", flat=True)) == {"gate 3"}


def test_a_hidden_service_is_not_offered_for_extra_visits(staff):
    contract = contract_with(visits=1, payments=("500",))
    hide("painting")
    form = staff.get(contract.get_absolute_url()).context["extend_form"]
    assert "painting" not in [str(v) for v, _ in form.fields["service_type"].choices]


def test_a_visit_row_offers_only_active_services_and_its_own(staff):
    contract = contract_with(visits=1, payments=("500",), service_type="painting")
    hide("painting")
    hide("carpentry")
    form = staff.get(url("update", contract)).context["visits"].forms[0]
    codes = [str(v) for v, _ in form.fields["service_type"].choices]
    assert "painting" in codes and "carpentry" not in codes
