"""Customer identity: Arabic name required, English name and mobile optional, unified number, secondary number."""

import pytest
from django.core.exceptions import ValidationError
from django.urls import reverse

from customers.forms import CustomerForm
from customers.models import Customer
from customers.tests.factories import BusinessCustomerFactory, CustomerFactory

pytestmark = pytest.mark.django_db

ARABIC = "شركة أبراج الرياض"


def errors(customer):
    with pytest.raises(ValidationError) as exc:
        customer.full_clean()
    return exc.value.message_dict


def data(**overrides):
    return {"name_ar": ARABIC, "kind": "business", "is_active": "on", **overrides}


@pytest.fixture
def sales(client_with_perms):
    return client_with_perms("view_customer", "add_customer", "change_customer")


# --- names and mobile ---------------------------------------------------------------------

def test_arabic_name_alone_is_enough():
    form = CustomerForm(data())
    assert form.is_valid(), form.errors
    customer = form.save()
    assert (customer.name, customer.mobile) == ("", "")
    assert str(customer) == ARABIC


def test_arabic_name_is_required_on_the_form():
    form = CustomerForm(data(name="Riyadh Towers", name_ar=""))
    assert set(form.errors) == {"name_ar"}


def test_customer_without_an_arabic_name_is_told_where_to_add_it():
    old = CustomerFactory.build(name="Old Customer", name_ar="")
    assert "Arabic name" in errors(old)["name_ar"][0] and "Old Customer" in str(old)


@pytest.mark.parametrize("value", ["Riyadh Towers", "12345"])
def test_arabic_name_must_contain_arabic_letters(value):
    assert "name_ar" in errors(CustomerFactory.build(name_ar=value))


def test_english_name_is_shown_first_when_there_is_one():
    assert str(CustomerFactory.build(name="Riyadh Towers", name_ar=ARABIC)) == "Riyadh Towers"


def test_mobile_is_still_checked_when_given():
    assert "mobile" in errors(CustomerFactory.build(mobile="123"))


def test_several_customers_without_a_mobile():
    CustomerFactory(mobile="")
    CustomerFactory(mobile="")
    CustomerFactory.build(mobile="").full_clean()


def test_pages_show_an_arabic_only_customer(sales):
    customer = CustomerFactory(name="", name_ar=ARABIC, mobile="")
    listing = sales.get(reverse("customers:list")).content.decode()
    detail = sales.get(customer.get_absolute_url()).content.decode()
    edit = sales.get(reverse("customers:update", args=[customer.pk])).content.decode()
    assert f'<span class="person-name">{ARABIC}</span>' in listing
    assert listing.count(ARABIC) == 1                              # not repeated below itself
    assert f"<h1>{ARABIC} " in detail and f"<title>{ARABIC} " in detail
    assert 'class="avatar avatar-lg">?' not in detail
    assert f"<h1>Edit {ARABIC}</h1>" in edit


def test_saved_message_names_an_arabic_only_customer(sales):
    response = sales.post(reverse("customers:create"), data(), follow=True)
    assert any(ARABIC in str(m) for m in response.context["messages"])


# --- unified national number -----------------------------------------------------------------

@pytest.mark.parametrize("bad", ["123", "70101010101", "70101O1010"])
def test_unified_number_has_10_digits(bad):
    assert "unified_number" in errors(BusinessCustomerFactory.build(unified_number=bad))


def test_unified_number_is_optional_and_for_businesses_only():
    BusinessCustomerFactory.build(unified_number="").full_clean()
    BusinessCustomerFactory.build(unified_number="7010101010").full_clean()
    assert "unified_number" in errors(CustomerFactory.build(unified_number="7010101010"))


def test_search_by_unified_number():
    found = BusinessCustomerFactory(unified_number="7010101010")
    BusinessCustomerFactory(unified_number="7020202020", vat_number="")
    assert list(Customer.objects.search("7010101010")) == [found]


# --- national address: secondary number ----------------------------------------------------------

@pytest.mark.parametrize("bad", ["12", "12345", "12a4"])
def test_secondary_number_has_4_digits(bad):
    assert "secondary_number" in errors(BusinessCustomerFactory.build(secondary_number=bad))


def test_secondary_number_follows_the_postal_code_in_the_address():
    customer = BusinessCustomerFactory.build(secondary_number="5678")
    assert customer.address_line == "1234 King Fahd Road, Al Olaya, Riyadh 12211-5678"


def test_secondary_number_without_a_postal_code():
    customer = CustomerFactory.build(secondary_number="5678", city="Jeddah")
    assert customer.address_line == "Jeddah 5678"


def test_new_fields_are_entered_and_shown(sales):
    page = sales.get(reverse("customers:create")).content.decode()
    assert 'name="unified_number"' in page and 'name="secondary_number"' in page
    response = sales.post(reverse("customers:create"), data(
        unified_number="7010101010", secondary_number="5678", postal_code="12211", city="Riyadh"), follow=True)
    html = response.content.decode()
    assert "Unified No. 7010101010" in html and "12211-5678" in html
