"""Lists page: the users keep the services, expense categories and departments themselves."""

import pytest
from django.urls import reverse
from django.utils import translation

from expenses.models import ExpenseCategory
from hr.models import Department
from jobs.models import ServiceType

pytestmark = pytest.mark.django_db

LISTS = reverse("core:lists")


def add(kind):
    return reverse("core:list_add", args=[kind])


def edit(kind, obj):
    return reverse("core:list_edit", args=[kind, obj.pk])


@pytest.fixture
def manager(client_with_perms):
    return client_with_perms("add_servicetype", "change_servicetype", "add_expensecategory",
                             "change_expensecategory", "add_department", "change_department")


def test_the_page_shows_each_list(manager):
    html = manager.get(LISTS).content.decode()
    for text in ("Services", "Expense categories", "Departments", "صيانة التكييف", "Plumbing",
                 add("services"), add("expense-categories"), add("departments")):
        assert text in html, text


def test_the_page_needs_a_list_permission(no_perm_client):
    assert no_perm_client.get(LISTS).status_code == 403


def test_the_page_needs_a_login(client):
    assert client.get(LISTS).status_code == 302


def test_only_the_lists_the_user_may_change_are_shown(client_with_perms):
    html = client_with_perms("change_servicetype").get(LISTS).content.decode()
    assert "Plumbing" in html and add("departments") not in html and add("services") not in html
    assert edit("services", ServiceType.objects.get(code="plumbing")) in html


def test_sidebar_links_the_page_for_list_keepers(manager, client_with_perms):
    assert f'href="{LISTS}"' in manager.get(reverse("home")).content.decode()


def test_sidebar_hides_the_page_from_others(client_with_perms):
    html = client_with_perms("view_job").get(reverse("home")).content.decode()
    assert f'href="{LISTS}"' not in html


def test_add_a_service(manager):
    response = manager.post(add("services"), {"name_en": "Pest control", "name_ar": "مكافحة الحشرات",
                                              "is_active": "on"})
    assert response.status_code == 302 and response.url == LISTS + "#services"
    service = ServiceType.objects.get(name_en="Pest control")
    assert (service.code, service.name_ar, service.is_active) == ("pest-control", "مكافحة الحشرات", True)


def test_a_service_needs_both_names(manager):
    response = manager.post(add("services"), {"name_en": "Pest control", "name_ar": ""})
    assert response.status_code == 200 and "name_ar" in response.context["form"].errors
    assert not ServiceType.objects.filter(name_en="Pest control").exists()


def test_a_service_name_is_not_used_twice(manager):
    response = manager.post(add("services"), {"name_en": "Plumbing", "name_ar": "سباكة"})
    assert response.status_code == 200 and "name_en" in response.context["form"].errors


def test_rename_and_hide_a_service(manager):
    service = ServiceType.objects.get(code="painting")
    response = manager.post(edit("services", service), {"name_en": "Paint works", "name_ar": "أعمال الدهان"})
    service.refresh_from_db()
    assert response.status_code == 302
    assert (service.code, service.name_en, service.name_ar, service.is_active) == (
        "painting", "Paint works", "أعمال الدهان", False)


def test_edit_form_shows_the_current_values(manager):
    response = manager.get(edit("services", ServiceType.objects.get(code="ac")))
    html = response.content.decode()
    assert 'value="AC maintenance"' in html and "صيانة التكييف" in html and 'name="is_active"' in html


def test_add_an_expense_category(manager):
    response = manager.post(add("expense-categories"), {"name_en": "Fuel and transport", "name_ar": "وقود",
                                                        "is_active": "on"})
    category = ExpenseCategory.objects.get(name_en="Fuel and transport")
    assert response.url == LISTS + "#expense-categories"
    assert (category.code, category.name_ar, category.is_active) == ("fuel-and-transport", "وقود", True)


def test_add_a_department_without_an_active_box(manager):
    response = manager.post(add("departments"), {"name_en": "Site works", "name_ar": ""})
    department = Department.objects.get(name_en="Site works")
    assert response.url == LISTS + "#departments" and department.code == "site-works"
    assert "is_active" not in manager.get(add("departments")).context["form"].fields


def test_a_second_department_with_the_same_name_gets_its_own_code(manager):
    for _ in range(2):
        manager.post(add("departments"), {"name_en": "Site works", "name_ar": ""})
    assert sorted(Department.objects.values_list("code", flat=True)) == ["site-works", "site-works-2"]


def test_adding_needs_the_add_permission(client_with_perms):
    client = client_with_perms("change_servicetype")
    assert client.get(add("services")).status_code == 403
    assert client.post(add("services"), {"name_en": "X", "name_ar": "Y"}).status_code == 403
    assert not ServiceType.objects.filter(name_en="X").exists()


def test_editing_needs_the_change_permission(client_with_perms):
    client = client_with_perms("add_servicetype")
    service = ServiceType.objects.get(code="ac")
    assert client.post(edit("services", service), {"name_en": "X", "name_ar": "Y"}).status_code == 403
    service.refresh_from_db()
    assert service.name_en == "AC maintenance"


def test_an_unknown_list_is_not_found(manager):
    assert manager.get(add("units")).status_code == 404
    assert manager.get(reverse("core:list_edit", args=["services", 999999])).status_code == 404


def test_the_page_in_arabic(manager):
    with translation.override("ar"):                    # restores English for the next tests
        html = manager.get(LISTS, HTTP_ACCEPT_LANGUAGE="ar").content.decode()
    assert "الخدمات" in html


# --- found by the break check -------------------------------------------------------------------

def test_codes_are_short_unique_and_never_empty():
    from core.codes import unique_code
    long = unique_code(Department, "Mechanical, electrical and plumbing works")
    assert len(long) <= 20 and long.startswith("mechanical")
    assert unique_code(Department, "!!!", fallback="department") == "department"


def test_without_the_change_permission_there_are_no_edit_links(client_with_perms):
    html = client_with_perms("add_servicetype").get(LISTS).content.decode()
    assert add("services") in html and edit("services", ServiceType.objects.get(code="ac")) not in html


def test_sidebar_link_reads_lists(manager):
    html = manager.get(reverse("home")).content.decode()
    assert f'href="{LISTS}"' in html and "<span>Lists</span>" in html
