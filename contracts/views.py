from io import BytesIO

import openpyxl
from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.core.exceptions import ValidationError
from django.http import FileResponse, Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone, translation
from django.utils.translation import gettext as _
from django.views.decorators.http import require_POST

from contracts import services
from contracts.forms import ContractForm
from contracts.models import Contract, ContractAttachment
from hr.models import Employee

ENDING_DAYS = 60
XLSX = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"


def _filtered(request):
    f = {k: request.GET.get(k, "").strip() for k in ("status", "q")}
    qs = Contract.objects.all()
    if f["status"] == "ending":
        qs = qs.ending_within(ENDING_DAYS)
    elif f["status"] in Contract.Status.values:
        qs = qs.filter(status=f["status"])
    return qs.search(f["q"]), f


@login_required
@permission_required("contracts.view_contract", raise_exception=True)
def contract_list(request):
    qs, f = _filtered(request)
    return render(request, "contracts/contract_list.html", {
        "contracts": qs, "f": f, "statuses": Contract.Status.choices, "ending_days": ENDING_DAYS})


@login_required
@permission_required("contracts.view_contract", raise_exception=True)
def contract_export(request):
    """The list as Excel. Text cells are forced to strings so a name like "=1+1" never becomes a formula."""
    qs, _f = _filtered(request)
    book = openpyxl.Workbook()
    sheet = book.active
    sheet.append([
        _("Contract no."), _("Name (English)"), _("Name (Arabic)"), _("Nationality"), _("ID / iqama no."),
        _("Passport no."), _("Position"), _("Start date"), _("End date"), _("Total salary"), _("Status")])
    for c in qs:
        sheet.append([c.number, c.name_en, c.name_ar, str(c.get_nationality_display()), c.id_number, c.passport_no,
                      c.position_en, c.start_date, c.end_date, c.total, str(c.get_status_display())])
        for cell in sheet[sheet.max_row]:
            if isinstance(cell.value, str):
                cell.data_type = "s"
    buffer = BytesIO()
    book.save(buffer)
    response = HttpResponse(buffer.getvalue(), content_type=XLSX)
    response["Content-Disposition"] = f'attachment; filename="contracts_{timezone.localdate()}.xlsx"'
    return response


def _form_page(request, form, contract=None):
    return render(request, "contracts/contract_form.html", {"form": form, "contract": contract})


@login_required
@permission_required("contracts.add_contract", raise_exception=True)
def contract_create(request):
    initial, employee_id = {}, request.GET.get("employee", "")
    if employee_id.isdigit() and request.user.has_perm("hr.view_employee"):
        employee = Employee.objects.active().filter(pk=employee_id).first()
        initial = services.initial_for(employee, timezone.localdate()) if employee else {}
    form = ContractForm(request.POST or None, initial=initial)
    if request.method == "POST" and form.is_valid():
        form.instance.created_by = request.user
        contract = form.save()
        messages.success(request, _("Contract %(no)s saved as a draft.") % {"no": contract.number})
        return redirect(contract)
    return _form_page(request, form)


@login_required
@permission_required("contracts.change_contract", raise_exception=True)
def contract_edit(request, pk):
    contract = get_object_or_404(Contract, pk=pk)
    if not contract.is_editable:
        messages.error(request, _("Only draft or rejected contracts can be edited."))
        return redirect(contract)
    form = ContractForm(request.POST or None, instance=contract)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, _("Contract saved."))
        return redirect(contract)
    return _form_page(request, form, contract)


@login_required
@permission_required("contracts.view_contract", raise_exception=True)
def contract_detail(request, pk):
    contract = get_object_or_404(
        Contract.objects.select_related("employee", "created_by", "submitted_by", "decided_by"), pk=pk)
    can_change = request.user.has_perm("contracts.change_contract")
    can_decide = request.user.has_perm("contracts.approve_contract")
    return render(request, "contracts/contract_detail.html", {
        "contract": contract, "attachments": contract.attachments.select_related("uploaded_by"),
        "can_edit": can_change and contract.is_editable, "can_attach": can_change,
        "can_decide": can_decide and contract.status == Contract.Status.PENDING,
        "can_cancel": can_decide and contract.status != Contract.Status.CANCELLED,
    })


@login_required
@permission_required("contracts.view_contract", raise_exception=True)
def contract_print(request, pk):
    contract = get_object_or_404(Contract, pk=pk)
    date = contract.issued_on or timezone.localdate()
    with translation.override("ar"):
        nationality_ar = str(contract.get_nationality_display())
    with translation.override("en"):
        nationality_en = str(contract.get_nationality_display())
    return render(request, "contracts/contract_print.html", {
        "contract": contract, "date": date, "hijri": services.hijri(date), "sections": services.clauses_for(contract),
        "nationality_en": nationality_en, "nationality_ar": nationality_ar,
        "is_final": contract.status == Contract.Status.APPROVED,
        "company": {"name": settings.COMPANY_NAME, "name_ar": settings.COMPANY_NAME_AR,
                    "cr": settings.COMPANY_CR_NUMBER, "unified": settings.COMPANY_UNIFIED_NUMBER,
                    "address": settings.COMPANY_ADDRESS, "phone": settings.COMPANY_PHONE, "logo": settings.COMPANY_LOGO,
                    "rep": settings.COMPANY_REPRESENTATIVE, "rep_ar": settings.COMPANY_REPRESENTATIVE_AR},
    })


def _run(request, pk, action, success):
    contract = get_object_or_404(Contract, pk=pk)
    try:
        action(contract)
    except ValidationError as exc:
        messages.error(request, " ".join(exc.messages))
    else:
        messages.success(request, success)
    return redirect(contract)


@login_required
@require_POST
@permission_required("contracts.change_contract", raise_exception=True)
def contract_submit(request, pk):
    return _run(request, pk, lambda c: services.submit(c, request.user), _("Contract sent for approval."))


@login_required
@require_POST
@permission_required("contracts.approve_contract", raise_exception=True)
def contract_approve(request, pk):
    return _run(request, pk, lambda c: services.approve(c, request.user), _("Contract approved."))


@login_required
@require_POST
@permission_required("contracts.approve_contract", raise_exception=True)
def contract_reject(request, pk):
    return _run(request, pk, lambda c: services.reject(c, request.user, request.POST.get("note", "")),
                _("Contract rejected."))


@login_required
@require_POST
@permission_required("contracts.approve_contract", raise_exception=True)
def contract_cancel(request, pk):
    return _run(request, pk, lambda c: services.cancel(c, request.user, request.POST.get("note", "")),
                _("Contract cancelled."))


@login_required
@require_POST
@permission_required("contracts.change_contract", raise_exception=True)
def contract_attach(request, pk):
    def attach(contract):
        attachment = ContractAttachment(contract=contract, file=request.FILES.get("file"), uploaded_by=request.user)
        attachment.full_clean()
        attachment.save()
    return _run(request, pk, attach, _("File attached."))


@login_required
@permission_required("contracts.view_contract", raise_exception=True)
def attachment_download(request, pk, attachment_pk):
    """Signed contracts and IDs are never exposed under a public /media/ URL."""
    attachment = get_object_or_404(ContractAttachment, pk=attachment_pk, contract_id=pk)
    try:
        handle = attachment.file.open("rb")
    except FileNotFoundError as exc:
        raise Http404 from exc
    return FileResponse(handle, filename=str(attachment))
