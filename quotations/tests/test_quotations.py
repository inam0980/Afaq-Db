"""Quotations: lines and totals, sent / accepted / rejected / expired, and what an accepted one becomes."""

import datetime as dt
from decimal import Decimal as D

import pytest
from django.core.exceptions import ValidationError
from django.urls import reverse
from django.utils import timezone

from customers.tests.factories import BusinessCustomerFactory, CustomerFactory
from invoicing.models import Invoice
from invoicing.services import create_from_job
from jobs.models import Job
from quotations import services
from quotations.models import Quotation
from quotations.tests.factories import QuotationFactory, quotation_with
from service_contracts.models import ServiceContract

pytestmark = pytest.mark.django_db
LIST, CREATE = reverse("quotations:list"), reverse("quotations:create")


def today():
    return timezone.localdate()


def url(name, quotation):
    return reverse(f"quotations:{name}", args=[quotation.pk])


@pytest.fixture
def staff(client_with_perms):
    return client_with_perms(
        "view_quotation", "add_quotation", "change_quotation", "add_job", "view_job", "add_invoice", "view_invoice",
        "add_servicecontract", "view_servicecontract", "view_customer")


def accepted(*prices, **kwargs):
    quotation = quotation_with(*prices, **kwargs)
    services.send(quotation)
    return services.accept(quotation)


def line(i, **values):
    row = {"description": f"Item {i}", "unit": "PCS", "quantity": "1", "unit_price": "100", "discount": "0",
           "vat_rate": "15", **values}
    return {f"lines-{i}-{k}": v for k, v in row.items()}


def payload(customer, *lines, initial=0, **header):
    data = {"customer": customer.pk, "title": "Tower AC", "kind": "work", "service_type": "ac", "duration_months": "",
            "issue_date": today().isoformat(),
            "valid_until": (today() + dt.timedelta(days=15)).isoformat(), "site_address": "", "notes": "",
            "lines-TOTAL_FORMS": len(lines), "lines-INITIAL_FORMS": initial, "lines-MIN_NUM_FORMS": 1,
            "lines-MAX_NUM_FORMS": 1000, "services-TOTAL_FORMS": 0, "services-INITIAL_FORMS": 0,
            "services-MIN_NUM_FORMS": 0, "services-MAX_NUM_FORMS": 1000, **header}
    for row in lines:
        data |= row
    return data


# --- model ----------------------------------------------------------------------------------

def test_numbers_and_name():
    first, second = QuotationFactory(title="Tower AC"), QuotationFactory()
    assert first.number.startswith("QT-") and int(second.number[3:]) == int(first.number[3:]) + 1
    number = first.number
    first.save()
    assert Quotation.objects.get(pk=first.pk).number == number and str(first) == f"{number} - Tower AC"


def test_totals_with_discount_and_vat():
    quotation = quotation_with("1000", "50")
    item = quotation.lines.first()
    item.discount = D("100")
    item.save()
    services.recalculate(quotation)
    assert (quotation.subtotal, quotation.vat_amount, quotation.total) == (D("950.00"), D("142.50"), D("1092.50"))


def test_cannot_end_before_it_starts():
    quotation = QuotationFactory.build(customer=CustomerFactory(), valid_until=today() - dt.timedelta(days=1))
    with pytest.raises(ValidationError) as exc:
        quotation.full_clean(exclude=["created_by"])
    assert "valid_until" in exc.value.message_dict
    quotation.valid_until = quotation.issue_date
    quotation.full_clean(exclude=["created_by"])


def test_state_of_each_quotation_agrees_with_the_lists():
    quotes = {"draft": quotation_with("1"), "sent": services.send(quotation_with("1")),
              "accepted": accepted("1"), "expired": services.send(quotation_with("1"))}
    quotes["rejected"] = services.reject(services.send(quotation_with("1")), "Too expensive")
    yesterday = today() - dt.timedelta(days=1)
    for name in ("expired", "accepted", "draft"):                    # only a quotation still waiting can expire
        Quotation.objects.filter(pk=quotes[name].pk).update(valid_until=yesterday, issue_date=yesterday)
    for state, quotation in quotes.items():
        quotation.refresh_from_db()
        assert quotation.state == state
        assert list(Quotation.objects.in_state(state)) == [quotation]


def test_last_valid_day_is_still_open():
    quotation = services.send(quotation_with("1", valid_until=today()))
    assert quotation.state == "sent" and not Quotation.objects.in_state("expired").exists()
    assert services.accept(quotation).state == "accepted"


def test_search():
    quotation = QuotationFactory(title="Tower AC", customer=CustomerFactory(name="Zahra", name_ar="زهرة"))
    QuotationFactory()
    for query in (quotation.number, "tower", "zahra", "زهرة"):
        assert list(Quotation.objects.search(query)) == [quotation], query


# --- draft -> sent -> accepted / rejected ---------------------------------------------------------

@pytest.mark.parametrize("prices", [(), ("0",)])
def test_empty_quotation_is_not_sent(prices):
    with pytest.raises(ValidationError):
        services.send(quotation_with(*prices))


def test_outdated_quotation_is_not_sent_or_accepted():
    quotation = quotation_with("100")
    yesterday = today() - dt.timedelta(days=1)
    Quotation.objects.update(issue_date=yesterday, valid_until=yesterday)
    with pytest.raises(ValidationError, match="expired"):
        services.send(quotation)
    Quotation.objects.update(status="sent")
    with pytest.raises(ValidationError, match="expired"):
        services.accept(quotation)


def test_steps_follow_their_order():
    draft = quotation_with("100")
    for action in (lambda: services.accept(draft), lambda: services.reject(draft, "x"), lambda: services.revise(draft)):
        with pytest.raises(ValidationError):
            action()
    services.send(draft)
    with pytest.raises(ValidationError):
        services.send(draft)
    services.accept(draft)
    with pytest.raises(ValidationError):
        services.reject(draft, "x")


def test_rejection_keeps_the_reason():
    quotation = services.send(quotation_with("100"))
    with pytest.raises(ValidationError, match="reason"):
        services.reject(quotation, "  ")
    assert services.reject(quotation, " Too expensive ").reject_reason == "Too expensive"


def test_revising_opens_the_quotation_again():
    quotation = services.reject(services.send(quotation_with("100")), "Too expensive")
    revised = services.revise(quotation)
    assert (revised.state, revised.reject_reason, revised.number) == ("draft", "", quotation.number)
    assert services.revise(accepted("100")).state == "draft"


# --- an accepted quotation becomes one thing --------------------------------------------------------

def test_becomes_a_job_with_the_price(admin_user):
    quotation = accepted("600", "50", title="Tower AC", site_address="Gate 3")
    job = services.create_job(quotation, admin_user)
    assert (job.customer, job.title, job.service_type_id, job.site_address, job.quoted_amount, job.created_by) == (
        quotation.customer, "Tower AC", "ac", "Gate 3", D("650.00"), admin_user)
    assert quotation.number in job.description and quotation.lines.first().description in job.description
    quotation.refresh_from_db()
    assert quotation.job == job and quotation.result == job
    Job.objects.filter(pk=job.pk).update(status="completed")
    assert create_from_job(job, admin_user).total == quotation.total


def test_becomes_a_draft_invoice_with_the_same_lines(admin_user):
    quotation = accepted("1000", "50")
    first = quotation.lines.first()
    first.unit, first.quantity, first.discount, first.vat_rate = "KG", D("2"), D("100"), D("0")
    first.save()
    services.recalculate(quotation)
    invoice = services.create_invoice(quotation, admin_user)
    assert invoice.is_draft and invoice.created_by == admin_user and invoice.customer == quotation.customer
    assert invoice.issue_date == today() and invoice.due_date > today() and quotation.number in invoice.notes
    copied = [(x.description, x.unit, x.quantity, x.unit_price, x.discount, x.vat_rate) for x in invoice.lines.all()]
    assert copied == [(x.description, x.unit, x.quantity, x.unit_price, x.discount, x.vat_rate)
                      for x in quotation.lines.all()]
    assert (invoice.subtotal, invoice.vat_amount, invoice.total) == (
        quotation.subtotal, quotation.vat_amount, quotation.total)


def test_only_accepted_quotations_are_used(admin_user):
    for quotation in (quotation_with("1"), services.send(quotation_with("1"))):
        for create in (services.create_job, services.create_invoice):
            with pytest.raises(ValidationError, match="accepted"):
                create(quotation, admin_user)
    assert not Job.objects.exists() and not Invoice.objects.exists()


def test_a_quotation_is_used_once(admin_user):
    quotation = accepted("100")
    services.create_job(quotation, admin_user)
    for action in (lambda: services.create_job(quotation, admin_user),
                   lambda: services.create_invoice(quotation, admin_user), lambda: services.revise(quotation)):
        with pytest.raises(ValidationError, match="already"):
            action()
    assert Job.objects.count() == 1 and not Invoice.objects.exists()


def test_deleted_draft_invoice_frees_the_quotation(admin_user):
    quotation = accepted("100")
    services.create_invoice(quotation, admin_user).delete()
    quotation.refresh_from_db()
    assert quotation.result is None
    services.create_job(quotation, admin_user)


def test_zero_rated_lines_go_straight_to_an_invoice(admin_user):
    """A job or a contract is always billed with 15% VAT, which would change the agreed total."""
    quotation = accepted("100")
    quotation.lines.update(vat_rate=D("0"))
    with pytest.raises(ValidationError, match="15%"):
        services.create_job(quotation, admin_user)
    with pytest.raises(ValidationError, match="15%"):
        services.check_usable(quotation, standard_vat_only=True)
    services.create_invoice(quotation, admin_user)


def test_long_quotation_fits_in_the_job(admin_user):
    quotation = accepted(*["1"] * 40, title="x" * 150)
    assert services.create_job(quotation, admin_user).title == "x" * 150


# --- form ------------------------------------------------------------------------------------------------

def test_create(staff):
    response = staff.post(CREATE, payload(BusinessCustomerFactory(), line(0, discount="10"), line(1, unit="LM")))
    quotation = Quotation.objects.get()
    assert response.status_code == 302 and response.url == quotation.get_absolute_url()
    assert quotation.state == "draft" and quotation.created_by.username == "custom_user"
    assert quotation.lines.count() == 2 and quotation.total == D("218.50")


def test_form_defaults_and_line_tools(staff):
    customer = BusinessCustomerFactory(cr_number="1010101010")
    response = staff.get(CREATE, {"customer": customer.pk})
    form = response.context["form"]
    assert form["issue_date"].value() == today() and form["valid_until"].value() == today() + dt.timedelta(days=30)
    assert form["customer"].value() == str(customer.pk)
    assert "1010101010" in dict(response.context["customer_details"][customer.pk]).values()
    html = response.content.decode()
    assert "data-add-line" in html and 'name="lines-__prefix__-unit"' in html and "js/invoice-lines.js" in html


def test_form_needs_a_line_and_checks_discounts(staff):
    customer = CustomerFactory()
    assert staff.post(CREATE, payload(customer, line(0, DELETE="on"))).status_code == 200
    assert staff.post(CREATE, payload(customer, line(0, discount="101"))).status_code == 200
    assert not Quotation.objects.exists()


def test_edit_a_draft(staff):
    quotation = quotation_with("100", "200")
    first, second = quotation.lines.all()
    response = staff.post(url("update", quotation), payload(
        quotation.customer, line(0, id=first.pk, unit_price="70"), line(1, id=second.pk, DELETE="on"), initial=2))
    assert response.status_code == 302
    quotation.refresh_from_db()
    assert quotation.lines.get() == first and quotation.subtotal == D("70.00")


def test_zero_vat_stays_selected_when_edited(staff):
    quotation = quotation_with("100")
    quotation.lines.update(vat_rate=D("0"))
    assert '<option value="0" selected>' in staff.get(url("update", quotation)).content.decode()


def test_sent_quotation_is_not_edited(staff):
    quotation = services.send(quotation_with("100"))
    data = payload(quotation.customer, line(0, id=quotation.lines.get().pk, unit_price="1"), initial=1)
    assert staff.get(url("update", quotation)).url == quotation.get_absolute_url()
    assert staff.post(url("update", quotation), data).url == quotation.get_absolute_url()
    quotation.refresh_from_db()
    assert quotation.subtotal == D("100.00")


def test_inactive_customers_are_offered_only_where_already_used(staff):
    gone = CustomerFactory(is_active=False)
    assert gone not in staff.get(CREATE).context["form"].fields["customer"].queryset
    mine = quotation_with("1", customer=gone)
    assert gone in staff.get(url("update", mine)).context["form"].fields["customer"].queryset


# --- pages -------------------------------------------------------------------------------------------------

def test_printed_quotation(staff):
    quotation = quotation_with("1000", title="Tower AC", notes="50% in advance", customer=BusinessCustomerFactory(
        name="Riyadh Towers", name_ar="أبراج الرياض", cr_number="1010101010", unified_number="7010101010"))
    item = quotation.lines.get()
    item.unit, item.discount = "LM", D("100")
    item.save()
    services.recalculate(quotation)
    draft = staff.get(quotation.get_absolute_url()).content.decode()
    assert "DRAFT" in draft
    html = staff.get(services.send(quotation).get_absolute_url()).content.decode()
    for text in ("عرض سعر", "Quotation", quotation.number, "أبراج الرياض", "Riyadh Towers", "1010101010", "7010101010",
                 "<td>LM</td>", "الخصم", "قبل الضريبة", '<td class="num">900.00</td>', "VAT 15%", "900.00", "135.00", "1035.00", "50% in advance", "Valid until"):
        assert text in html, text
    assert "DRAFT" not in html and "Tax Invoice" not in html and "window.print()" in html


def test_list(staff):
    tower, villa = services.send(quotation_with("1", title="Tower AC")), quotation_with("1", title="Villa")
    assert set(staff.get(LIST).context["quotations"]) == {tower, villa}
    assert list(staff.get(LIST, {"state": "sent"}).context["quotations"]) == [tower]
    assert list(staff.get(LIST, {"q": "villa"}).context["quotations"]) == [villa]
    assert f'<a href="{LIST}" aria-current="page">' in staff.get(LIST).content.decode()


def test_customer_page_lists_quotations(staff):
    quotation = quotation_with("1")
    assert quotation.get_absolute_url() in staff.get(quotation.customer.get_absolute_url()).content.decode()


# --- actions ---------------------------------------------------------------------------------------------------

def test_whole_way_to_a_job(staff):
    quotation = quotation_with("100")
    staff.post(url("send", quotation))
    staff.post(url("reject", quotation), {"reason": "Too expensive"})
    staff.post(url("revise", quotation))
    staff.post(url("send", quotation))
    staff.post(url("accept", quotation))
    response = staff.post(url("job", quotation))
    assert response.url == Job.objects.get().get_absolute_url()
    html = staff.get(quotation.get_absolute_url()).content.decode()
    assert Job.objects.get().number in html
    for name in ("job", "contract", "invoice", "revise"):
        assert url(name, quotation) not in html                       # it has been used


def test_to_an_invoice(staff):
    quotation = accepted("100")
    assert staff.post(url("invoice", quotation)).url == Invoice.objects.get().get_absolute_url()
    quotation.refresh_from_db()
    assert quotation.result == Invoice.objects.get()
    staff.post(url("invoice", quotation))                                # a second click makes no second invoice
    assert Invoice.objects.count() == 1


def contract_data(quotation, **overrides):
    return {"customer": quotation.customer_id, "title": quotation.title, "start_date": "2027-01-01",
            "duration_months": "12", "total": "900", "site_address": "", "notes": "",
            "services-TOTAL_FORMS": 1, "services-INITIAL_FORMS": 0, "services-MIN_NUM_FORMS": 0,
            "services-MAX_NUM_FORMS": 1000, "services-0-service_type": "ac", "services-0-start_date": "2027-01-01",
            "services-0-visits": "4",
            "payments-TOTAL_FORMS": 1, "payments-INITIAL_FORMS": 0, "payments-MIN_NUM_FORMS": 0,
            "payments-MAX_NUM_FORMS": 1000, "payments-0-due_date": "2027-01-01", "payments-0-amount": "900", **overrides}


def test_to_a_service_contract(staff):
    quotation = accepted("900", title="Tower AC", notes="Filters included")
    response = staff.get(url("contract", quotation))
    form = response.context["form"]
    assert (form["customer"].value(), form["title"].value(), form["total"].value(), form["notes"].value(),
            form["start_date"].value()) == (quotation.customer_id, "Tower AC", D("900.00"), "Filters included", today())
    assert response.context["services"].initial == [{"service_type": "ac", "start_date": today(), "visits": 4}]
    quotation.refresh_from_db()
    assert quotation.result is None                                       # nothing is made until it is saved
    response = staff.post(url("contract", quotation), contract_data(quotation))
    contract = ServiceContract.objects.get()
    quotation.refresh_from_db()
    assert response.url == contract.get_absolute_url() and quotation.contract == contract
    assert contract.visits.count() == 4 and contract.total == D("900.00")
    again = staff.post(url("contract", quotation), contract_data(quotation), follow=True)
    assert "already" in again.content.decode() and ServiceContract.objects.count() == 1


def test_contract_taken_meanwhile_is_not_made_twice(staff, admin_user, monkeypatch):
    """Two people press the button together: the second contract is not saved."""
    quotation = accepted("900")
    original = services.check_usable

    def someone_is_faster(q, **kwargs):
        original(q, **kwargs)
        monkeypatch.setattr(services, "check_usable", original)
        services.create_job(q, admin_user)

    monkeypatch.setattr(services, "check_usable", someone_is_faster)
    response = staff.post(url("contract", quotation), contract_data(quotation), follow=True)
    assert "already" in response.content.decode() and not ServiceContract.objects.exists()


def test_errors_are_shown(staff):
    quotation = quotation_with("100")
    assert "accepted" in staff.post(url("job", quotation), follow=True).content.decode()
    assert "accepted" in staff.get(url("contract", quotation), follow=True).content.decode()
    services.send(quotation)
    assert "reason" in staff.post(url("reject", quotation), {"reason": ""}, follow=True).content.decode()
    quotation.refresh_from_db()
    assert quotation.state == "sent"


# --- permissions --------------------------------------------------------------------------------------------------

def test_viewer_only_reads(client_with_perms):
    viewer = client_with_perms("view_quotation")
    for quotation, names in ((quotation_with("1"), ["send"]), (services.send(quotation_with("1")), ["accept", "reject", "revise"]),
                             (accepted("1"), ["job", "contract", "invoice", "revise"])):
        html = viewer.get(quotation.get_absolute_url()).content.decode()
        for name in names:
            assert viewer.post(url(name, quotation)).status_code == 403, name
            assert url(name, quotation) not in html, name
    assert viewer.get(CREATE).status_code == 403 and viewer.get(url("update", quotation)).status_code == 403


def test_each_result_needs_its_own_permission(client_with_perms):
    quotation = accepted("1")
    editor = client_with_perms("view_quotation", "change_quotation", "add_quotation")
    for name in ("job", "contract", "invoice"):
        assert editor.post(url(name, quotation)).status_code == 403, name


def test_no_access_without_permission(no_perm_client):
    for target in (LIST, quotation_with("1").get_absolute_url()):
        assert no_perm_client.get(target).status_code == 403
    assert LIST not in no_perm_client.get(reverse("home")).content.decode()


def test_actions_refuse_get(staff):
    quotation = quotation_with("1")
    for name in ("send", "accept", "reject", "revise", "job", "invoice"):
        assert staff.get(url(name, quotation)).status_code == 405, name
