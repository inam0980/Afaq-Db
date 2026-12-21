"""A quotation for a service contract: its services, first dates and visits, printed and carried into the contract."""

import datetime as dt
from decimal import Decimal as D

import pytest
from django.core.exceptions import ValidationError
from django.urls import reverse
from django.utils import timezone

from customers.tests.factories import BusinessCustomerFactory
from quotations import services
from quotations.models import Quotation, QuotationService
from quotations.tests.factories import contract_quotation, quotation_with
from service_contracts.models import ServiceContract

pytestmark = pytest.mark.django_db
CREATE = reverse("quotations:create")


def today():
    return timezone.localdate()


def url(name, quotation):
    return reverse(f"quotations:{name}", args=[quotation.pk])


@pytest.fixture
def staff(client_with_perms):
    return client_with_perms(
        "view_quotation", "add_quotation", "change_quotation", "add_job", "view_job", "add_invoice", "view_invoice",
        "add_servicecontract", "view_servicecontract", "view_customer")


def rows(prefix, items, initial=0):
    out = {f"{prefix}-TOTAL_FORMS": len(items), f"{prefix}-INITIAL_FORMS": initial,
           f"{prefix}-MIN_NUM_FORMS": 0, f"{prefix}-MAX_NUM_FORMS": 1000}
    for i, item in enumerate(items):
        out |= {f"{prefix}-{i}-{k}": v for k, v in item.items()}
    return out


def payload(customer, services_rows, **header):
    line = {"description": "Annual maintenance", "unit": "SRV", "quantity": "1", "unit_price": "12000",
            "discount": "0", "vat_rate": "15"}
    return ({"customer": customer.pk, "title": "Tower maintenance", "kind": "contract", "service_type": "",
             "duration_months": "12", "issue_date": today().isoformat(),
             "valid_until": (today() + dt.timedelta(days=15)).isoformat(), "site_address": "", "notes": "", **header}
            | rows("lines", [line]) | rows("services", services_rows))


def service(kind, first, visits, **extra):
    return {"service_type": kind, "start_date": first, "visits": visits, **extra}


def accepted(quotation):
    services.send(quotation)
    return services.accept(quotation)


# --- the form ---------------------------------------------------------------------------------

def test_contract_quotation_with_the_sketch(staff):
    response = staff.post(CREATE, payload(BusinessCustomerFactory(), [
        service("plumbing", "2027-02-01", "4"), service("electrical", "2027-04-02", "6"),
        service("cleaning", "2027-05-04", "8", DELETE="on")]))
    quotation = Quotation.objects.get()
    assert response.status_code == 302 and quotation.kind == Quotation.Kind.CONTRACT
    assert [(s.service_type_id, s.start_date, s.visits) for s in quotation.services.all()] == [
        ("plumbing", dt.date(2027, 2, 1), 4), ("electrical", dt.date(2027, 4, 2), 6)]
    assert quotation.total == D("13800.00") and quotation.duration_months == 12


def test_contract_quotation_needs_a_service(staff):
    response = staff.post(CREATE, payload(BusinessCustomerFactory(), []))
    assert response.status_code == 200 and not Quotation.objects.exists()
    assert response.context["services"].non_form_errors()


@pytest.mark.parametrize(("day", "visits"), [("", "4"), ("2027-02-01", "0"), ("2027-02-01", "367")])
def test_bad_service_rows_are_refused(staff, day, visits):
    response = staff.post(CREATE, payload(BusinessCustomerFactory(), [service("plumbing", day, visits)]))
    assert response.status_code == 200 and not Quotation.objects.exists()


def test_services_must_fit_in_the_period(staff):
    response = staff.post(CREATE, payload(BusinessCustomerFactory(), [
        service("plumbing", "2027-01-01", "4"), service("electrical", "2028-01-01", "1")]))
    assert response.status_code == 200 and not Quotation.objects.exists()
    assert "period" in str(response.context["services"].errors)


def test_an_added_service_row_left_empty_is_an_error(staff):
    response = staff.post(CREATE, payload(BusinessCustomerFactory(), [
        service("plumbing", "2027-02-01", "4"), service("ac", "", "")]))
    assert response.status_code == 200 and not Quotation.objects.exists()


def test_contract_quotation_needs_a_duration(staff):
    response = staff.post(CREATE, payload(BusinessCustomerFactory(), [service("plumbing", "2027-02-01", "4")],
                                          duration_months=""))
    assert response.status_code == 200 and "duration_months" in response.context["form"].errors


def test_a_work_quotation_still_needs_its_service_and_keeps_no_rows(staff):
    customer = BusinessCustomerFactory()
    response = staff.post(CREATE, payload(customer, [], kind="work"))
    assert response.status_code == 200 and "service_type" in response.context["form"].errors
    response = staff.post(CREATE, payload(customer, [service("plumbing", "2027-02-01", "4")], kind="work",
                                          service_type="ac"))
    quotation = Quotation.objects.get()
    assert response.status_code == 302 and quotation.kind == "work" and not quotation.services.exists()


def test_rows_are_dropped_when_it_becomes_a_work_quotation(staff):
    quotation = contract_quotation()
    line = quotation.lines.get()
    data = payload(quotation.customer, [], kind="work", service_type="plumbing") | rows("lines", [
        {"id": line.pk, "description": "x", "unit": "SRV", "quantity": "1", "unit_price": "100", "discount": "0",
         "vat_rate": "15"}], 1)
    assert staff.post(url("update", quotation), data).status_code == 302
    assert not QuotationService.objects.exists()


def test_edit_keeps_and_changes_the_rows(staff):
    quotation = contract_quotation()
    first = quotation.services.get()
    line = quotation.lines.get()
    data = payload(quotation.customer, [
        {"id": first.pk, "service_type": "plumbing", "start_date": "2027-03-01", "visits": "2"},
        service("cleaning", "2027-04-01", "1")]) | rows("lines", [
            {"id": line.pk, "description": "x", "unit": "SRV", "quantity": "1", "unit_price": "100", "discount": "0",
             "vat_rate": "15"}], 1)
    data |= {"services-INITIAL_FORMS": 1}
    assert staff.post(url("update", quotation), data).status_code == 302
    assert [(s.service_type_id, s.visits) for s in quotation.services.all()] == [("plumbing", 2), ("cleaning", 1)]


def test_form_offers_the_kind_and_a_services_table(staff):
    html = staff.get(CREATE).content.decode()
    assert 'name="kind"' in html and 'data-formset="services"' in html
    assert 'name="services-__prefix__-visits"' in html and "js/quotation-form.js" in html


# --- printed ----------------------------------------------------------------------------------

def test_printed_contract_quotation(staff):
    quotation = contract_quotation()
    html = staff.get(quotation.get_absolute_url()).content.decode()
    for text in ("Service contract", "عقد خدمة", "12 months", "Plumbing", "2027-02-01", "Visits", "الزيارات"):
        assert text in html, text


def test_printed_work_quotation_has_no_services_table(staff):
    html = staff.get(quotation_with("100").get_absolute_url()).content.decode()
    assert "الزيارات" not in html


# --- accepted ---------------------------------------------------------------------------------

def test_accepted_contract_quotation_offers_only_the_contract(staff):
    quotation = accepted(contract_quotation())
    html = staff.get(quotation.get_absolute_url()).content.decode()
    assert url("contract", quotation) in html
    assert url("job", quotation) not in html and url("invoice", quotation) not in html


def test_contract_quotation_is_not_made_into_a_job_or_invoice(admin_user):
    quotation = accepted(contract_quotation())
    for make in (services.create_job, services.create_invoice):
        with pytest.raises(ValidationError, match="service contract"):
            make(quotation, admin_user)


def test_contract_form_is_filled_from_the_quotation(staff):
    quotation = accepted(contract_quotation(services_rows=[("electrical", dt.date(2027, 4, 2), 6),
                                                           ("plumbing", dt.date(2027, 2, 1), 4)]))
    response = staff.get(url("contract", quotation))
    form = response.context["form"]
    assert (form["start_date"].value(), form["duration_months"].value(), form["total"].value()) == (
        dt.date(2027, 2, 1), 12, D("12000.00"))
    assert response.context["services"].initial == [
        {"service_type": "electrical", "start_date": dt.date(2027, 4, 2), "visits": 6},
        {"service_type": "plumbing", "start_date": dt.date(2027, 2, 1), "visits": 4}]
    assert response.context["services"].total_form_count() == 2


def test_saved_contract_has_the_quoted_services(staff):
    quotation = accepted(contract_quotation())
    data = {"customer": quotation.customer_id, "title": quotation.title, "start_date": "2027-02-01",
            "duration_months": "12", "total": "12000", "site_address": "", "notes": ""}
    data |= rows("payments", [{"due_date": "2027-02-01", "amount": "12000"}])
    data |= rows("services", [service("plumbing", "2027-02-01", "4")])
    response = staff.post(url("contract", quotation), data)
    contract = ServiceContract.objects.get()
    quotation.refresh_from_db()
    assert response.url == contract.get_absolute_url() and quotation.contract == contract
    assert {v.service_type_id for v in contract.visits.all()} == {"plumbing"} and contract.visits.count() == 4


# --- found by the break check -------------------------------------------------------------------

def test_a_removed_row_does_not_move_the_period(staff):
    """A row crossed out with × is ignored, even when its date is far earlier than the others."""
    response = staff.post(CREATE, payload(BusinessCustomerFactory(), [
        service("plumbing", "2025-01-01", "4", DELETE="on"), service("electrical", "2027-06-01", "6")]))
    assert response.status_code == 302
    assert [s.service_type_id for s in Quotation.objects.get().services.all()] == ["electrical"]


def test_an_added_row_left_blank_is_an_error(staff):
    """'Add service' then nothing typed: the user must fill it in or remove it, it is not dropped silently."""
    response = staff.post(CREATE, payload(BusinessCustomerFactory(), [
        service("plumbing", "2027-02-01", "4"), service("", "", "")]))
    assert response.status_code == 200 and not Quotation.objects.exists()


def test_contract_end_follows_the_duration():
    quotation = contract_quotation(duration_months=6)
    assert (quotation.contract_start, quotation.contract_end) == (dt.date(2027, 2, 1), dt.date(2027, 7, 31))


def test_contract_form_takes_the_quoted_duration(staff):
    quotation = accepted(contract_quotation(duration_months=6))
    assert staff.get(url("contract", quotation)).context["form"]["duration_months"].value() == 6


def test_printed_services_show_their_visits(staff):
    quotation = contract_quotation(services_rows=[("plumbing", dt.date(2027, 2, 1), 7)])
    html = staff.get(quotation.get_absolute_url()).content.decode()
    assert '<td class="num">7</td>' in html


# --- services the users keep (Lists page) -------------------------------------------------------

def test_a_contract_quotation_keeps_no_single_service(staff):
    """The single-service box is hidden for a contract quotation; a value left in it is not kept."""
    response = staff.post(CREATE, payload(BusinessCustomerFactory(), [service("plumbing", "2027-02-01", "4")],
                                          service_type="ac"))
    assert response.status_code == 302 and Quotation.objects.get().service_type is None


def test_printed_services_have_both_names(staff):
    html = staff.get(contract_quotation().get_absolute_url()).content.decode()
    assert "Plumbing" in html and "السباكة" in html


def test_a_quoted_service_hidden_since_stays_on_the_edit_form(staff):
    from jobs.models import ServiceType
    quotation = contract_quotation(services_rows=[("painting", dt.date(2027, 2, 1), 2)])
    ServiceType.objects.filter(code="painting").update(is_active=False)
    form = staff.get(url("update", quotation)).context["services"].forms[0]
    assert "painting" in [str(v) for v, _ in form.fields["service_type"].choices]


def test_a_hidden_service_is_not_offered_on_a_new_service_row(staff):
    from jobs.models import ServiceType
    ServiceType.objects.filter(code="carpentry").update(is_active=False)
    empty = staff.get(CREATE).context["services"].empty_form
    assert "carpentry" not in [str(v) for v, _ in empty.fields["service_type"].choices]
