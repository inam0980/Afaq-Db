"""Contract pages: permissions, form, workflow buttons, print preview, attachments and Excel list."""

import datetime as dt
import io

import openpyxl
import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse
from django.utils import timezone

from contracts import services
from contracts.models import Contract
from contracts.tests.factories import ContractFactory, UserFactory
from hr.tests.factories import EmployeeFactory

pytestmark = pytest.mark.django_db
HR = ("view_contract", "add_contract", "change_contract")
S = Contract.Status


def url(name, contract=None, *extra):
    return reverse(f"contracts:{name}", args=[contract.pk, *extra] if contract else [])


def pending(**kwargs):
    return services.submit(ContractFactory(**kwargs), UserFactory())


def approved(**kwargs):
    return services.approve(pending(**kwargs), UserFactory())


def form_data(**changes):
    today = timezone.localdate()
    return {"name_en": "New Person", "name_ar": "شخص جديد", "nationality": "IN", "id_number": "2711111111",
            "date_of_birth": "1990-01-01", "position_en": "Painter", "position_ar": "دهان",
            "start_date": today.isoformat(), "end_date": (today + dt.timedelta(days=700)).isoformat(),
            "probation_days": "90", "basic": "1500", "housing": "0", "transport": "200", "other": "0", **changes}


def test_hr_creates_a_contract_for_a_candidate(client_with_perms):
    client = client_with_perms(*HR)
    response = client.post(url("create"), form_data())
    contract = Contract.objects.get()
    assert response.status_code == 302 and response.url == contract.get_absolute_url()
    assert contract.created_by.username == "custom_user" and contract.status == S.DRAFT and contract.employee is None
    page = client.get(contract.get_absolute_url()).content.decode()
    assert contract.number in page and "New Person" in page and "1,700.00" in page


def test_form_errors_are_shown(client_with_perms):
    page = client_with_perms(*HR).post(url("create"), form_data(name_ar="", end_date="2001-01-01")).content.decode()
    assert "has-error" in page and not Contract.objects.exists()


def test_create_is_prefilled_from_an_employee(client_with_perms):
    emp = EmployeeFactory(first_name="Rahul", last_name="Sharma")
    client = client_with_perms(*HR, "view_employee")
    page = client.get(url("create") + f"?employee={emp.pk}").content.decode()
    assert 'value="Rahul Sharma"' in page and emp.id_number in page
    assert client.get(url("create") + "?employee=abc").status_code == 200
    assert client.get(url("create") + "?employee=999999").status_code == 200
    assert url("create") + f"?employee={emp.pk}" in client.get(emp.get_absolute_url()).content.decode()


def test_employee_prefill_needs_employee_permission(client_with_perms):
    emp = EmployeeFactory(first_name="Hidden", last_name="Person")
    page = client_with_perms(*HR).get(url("create") + f"?employee={emp.pk}").content.decode()
    assert 'value="Hidden Person"' not in page and emp.id_number not in page


def test_edit_only_while_editable(client_with_perms):
    client = client_with_perms(*HR)
    draft = ContractFactory()
    assert client.post(url("edit", draft), form_data(name_en="Edited")).status_code == 302
    draft.refresh_from_db()
    assert draft.name_en == "Edited"
    locked = pending(id_number="2700009999")
    response = client.post(url("edit", locked), form_data(name_en="Hacked", id_number="2700009999"), follow=True)
    locked.refresh_from_db()
    assert locked.name_en != "Hacked"
    assert any(m.level_tag == "error" for m in response.context["messages"])


def test_submit_from_the_page(client_with_perms):
    client, contract = client_with_perms(*HR), ContractFactory()
    assert url("submit", contract) in client.get(contract.get_absolute_url()).content.decode()
    client.post(url("submit", contract))
    contract.refresh_from_db()
    assert contract.status == S.PENDING
    page = client.get(contract.get_absolute_url()).content.decode()
    assert url("approve", contract) not in page and url("submit", contract) not in page


def test_manager_approves_rejects_and_cancels(client_with_perms):
    client = client_with_perms("view_contract", "approve_contract")
    contract = pending()
    assert url("approve", contract) in client.get(contract.get_absolute_url()).content.decode()
    client.post(url("approve", contract))
    contract.refresh_from_db()
    assert contract.status == S.APPROVED
    client.post(url("cancel", contract), {"note": "Withdrawn"})
    contract.refresh_from_db()
    assert contract.status == S.CANCELLED
    other = pending()
    response = client.post(url("reject", other), {"note": ""}, follow=True)
    assert any(m.level_tag == "error" for m in response.context["messages"])
    client.post(url("reject", other), {"note": "Wrong"})
    other.refresh_from_db()
    assert other.status == S.REJECTED


@pytest.mark.parametrize("name", ["approve", "reject", "cancel"])
def test_hr_cannot_decide(client_with_perms, name):
    contract = pending()
    assert client_with_perms(*HR).post(url(name, contract), {"note": "x"}).status_code == 403


@pytest.mark.parametrize("name", ["list", "create", "export"])
def test_pages_need_permission(no_perm_client, name):
    assert no_perm_client.get(url(name)).status_code == 403


@pytest.mark.parametrize("name", ["detail", "edit", "print"])
def test_contract_pages_need_permission(no_perm_client, name):
    assert no_perm_client.get(url(name, ContractFactory())).status_code == 403


@pytest.mark.parametrize("name", ["submit", "attach"])
def test_viewer_cannot_change(client_with_perms, name):
    assert client_with_perms("view_contract").post(url(name, ContractFactory())).status_code == 403


@pytest.mark.parametrize("name", ["submit", "approve", "reject", "cancel", "attach"])
def test_actions_reject_get(client_with_perms, name):
    assert client_with_perms(*HR, "approve_contract").get(url(name, ContractFactory())).status_code == 405


# --- print ---------------------------------------------------------------------------

def test_print_preview_is_marked_until_approved(client_with_perms, settings):
    settings.COMPANY_NAME, settings.COMPANY_CR_NUMBER = "AFAQ TEST EST", "4030179240"
    settings.COMPANY_REPRESENTATIVE, settings.COMPANY_REPRESENTATIVE_AR = "Owner Name", "اسم المالك"
    client, draft, final = client_with_perms("view_contract"), ContractFactory(), approved()
    page = client.get(url("print", draft)).content.decode()
    assert "PREVIEW COPY ONLY" in page and "مرشح تجريبي" in page and "فني تكييف" in page
    assert "AFAQ TEST EST" in page and "4030179240" in page and "Owner Name" in page and "اسم المالك" in page
    assert "الهند" in page and "India" in page                      # nationality in both languages
    assert "company_logo.png" in page and "1-1" in page
    page = client.get(url("print", final)).content.decode()
    assert "PREVIEW COPY ONLY" not in page
    assert services.hijri(final.issued_on) in page


def test_print_shows_extra_terms_safely(client_with_perms):
    contract = ContractFactory(extra_terms_en="<script>alert(1)</script>", extra_terms_ar="شرط إضافي")
    page = client_with_perms("view_contract").get(url("print", contract)).content.decode()
    assert "<script>alert(1)" not in page and "&lt;script&gt;" in page and "شرط إضافي" in page


# --- attachments -----------------------------------------------------------------------

def test_attachment_upload_and_private_download(client_with_perms):
    client, contract = client_with_perms(*HR), approved()
    client.post(url("attach", contract), {"file": SimpleUploadedFile("signed.pdf", b"%PDF-1.4 x")})
    attachment = contract.attachments.get()
    link = url("attachment", contract, attachment.pk)
    assert link in client.get(contract.get_absolute_url()).content.decode()
    response = client.get(link)
    assert b"".join(response.streaming_content) == b"%PDF-1.4 x"
    assert client.get(url("attachment", ContractFactory(), attachment.pk)).status_code == 404
    attachment.file.storage.delete(attachment.file.name)
    assert client.get(link).status_code == 404


def test_bad_attachments_are_refused(client_with_perms):
    client, contract = client_with_perms(*HR), ContractFactory()
    for files in ({"file": SimpleUploadedFile("run.exe", b"MZ")}, {}):
        response = client.post(url("attach", contract), files, follow=True)
        assert any(m.level_tag == "error" for m in response.context["messages"])
    assert not contract.attachments.exists()


def test_attachment_download_needs_permission(no_perm_client):
    contract = ContractFactory()
    attachment = contract.attachments.create(file=SimpleUploadedFile("a.pdf", b"x"), uploaded_by=contract.created_by)
    assert no_perm_client.get(url("attachment", contract, attachment.pk)).status_code == 403


# --- list and export ---------------------------------------------------------------------

def test_list_filters_and_sidebar(client_with_perms):
    today = timezone.localdate()
    ending = approved(name_en="Ending Soon", start_date=today - dt.timedelta(days=600), end_date=today + dt.timedelta(days=20))
    draft = ContractFactory(name_en="Draft Person")
    client = client_with_perms("view_contract", "view_employee")
    page = client.get(url("list")).content.decode()
    assert ending.number in page and draft.number in page and 'aria-current="page"' in page
    for query, yes, no in (("?status=draft", draft, ending), ("?status=ending", ending, draft), ("?q=soon", ending, draft)):
        page = client.get(url("list") + query).content.decode()
        assert yes.number in page and no.number not in page
    assert "No contracts found" in client.get(url("list") + "?q=nobody").content.decode()


def test_excel_list_respects_filters_and_is_formula_safe(client_with_perms):
    ContractFactory(name_en="=1+1")
    approved(name_en="Other")
    response = client_with_perms("view_contract").get(url("export") + "?status=draft")
    sheet = openpyxl.load_workbook(io.BytesIO(response.content)).active
    rows = list(sheet.iter_rows())
    assert len(rows) == 2 and rows[1][1].value == "=1+1" and rows[1][1].data_type == "s"
    assert rows[1][-2].value == 2800


def test_admin_pages_open(admin_client):
    contract = ContractFactory()
    assert admin_client.get(reverse("admin:contracts_contract_change", args=[contract.pk])).status_code == 200
    assert admin_client.get(reverse("admin:contracts_contractclause_changelist")).status_code == 200
    assert admin_client.get(reverse("admin:contracts_contract_add")).status_code == 403


def test_sidebar_link_needs_permission(viewer_client):
    assert reverse("contracts:list") not in viewer_client.get(reverse("hr:employee_list")).content.decode()


def test_edit_form_opens_with_the_saved_values(client_with_perms):
    contract = ContractFactory(name_en="Saved Name")
    page = client_with_perms(*HR).get(url("edit", contract)).content.decode()
    assert 'value="Saved Name"' in page and contract.start_date.isoformat() in page
