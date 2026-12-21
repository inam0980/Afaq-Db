from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.core.exceptions import ValidationError
from django.core.paginator import Paginator
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.translation import gettext as _
from django.views.decorators.http import require_POST

from service_contracts import services
from service_contracts.forms import (
    ContractForm, ExtendForm, PaymentFormSet, ServiceRowFormSet, VisitDoneForm, VisitFormSet)
from service_contracts.models import ContractPayment, ServiceContract, State, Visit

PER_PAGE = 50


def _page(request, qs):
    params = request.GET.copy()
    number = params.pop("page", [None])[-1]
    return Paginator(qs, PER_PAGE).get_page(number), params.urlencode()


@login_required
@permission_required("service_contracts.view_servicecontract", raise_exception=True)
def contract_list(request):
    qs = ServiceContract.objects.select_related("customer").prefetch_related("visits__job")
    state, q = request.GET.get("state", ""), request.GET.get("q", "").strip()
    if state in State.values:
        qs = qs.in_state(state)
    page, query = _page(request, qs.search(q))
    return render(request, "service_contracts/contract_list.html", {
        "contracts": page, "query": query, "states": State.choices, "f": {"state": state, "q": q}})


@login_required
@permission_required("service_contracts.view_servicecontract", raise_exception=True)
def visit_list(request):
    """Every contract's visits in date order: open ones unless another status is chosen."""
    qs = Visit.objects.select_related("contract__customer", "job").current()
    status = request.GET.get("status", "")
    if status == "overdue":
        qs = qs.overdue()
    elif status in Visit.Status.values:
        qs = qs.with_status(status)
    elif status != "all":
        status, qs = "", qs.exclude(pk__in=Visit.objects.with_status("completed").values("pk"))
    page, query = _page(request, qs)
    return render(request, "service_contracts/visit_list.html", {
        "visits": page, "query": query, "statuses": Visit.Status.choices, "f": {"status": status}})


@login_required
@permission_required("service_contracts.view_servicecontract", raise_exception=True)
def contract_detail(request, pk):
    contract = get_object_or_404(
        ServiceContract.objects.select_related("customer", "created_by", "renewed_from")
        .prefetch_related("visits__job"), pk=pk)
    return render(request, "service_contracts/contract_detail.html", {
        "contract": contract, "renewal": ServiceContract.objects.filter(renewed_from=contract).first(),
        "payments": contract.payments.select_related("invoice"), "service_plan": contract.service_plan(),
        "extend_form": ExtendForm(initial={"service_type": contract.first_service_type}),
        "today": timezone.localdate()})


def edit_contract(request, contract, initial=None, on_save=None, services_initial=None):
    """Create and update: the contract, its payments, its services to plan and (once it exists) its visits,
    saved together. `on_save(contract)` runs in the same transaction (an accepted quotation is linked there)."""
    is_new = contract.pk is None
    data = request.POST or None
    form = ContractForm(data, instance=contract, initial=initial)
    payments = PaymentFormSet(data, instance=contract, prefix="payments")
    if services_initial is None:
        services_initial = [{"start_date": form["start_date"].value(), "visits": 4}] if is_new else []
    service_rows = ServiceRowFormSet(data, prefix="services", initial=services_initial)
    service_rows.required = is_new
    visits = None if is_new else VisitFormSet(
        data, instance=contract, prefix="visits", queryset=Visit.objects.select_related("job"))
    if request.method == "POST":
        valid = form.is_valid()
        payments.contract_total = form.cleaned_data.get("total")
        period = form.cleaned_data.get("start_date"), form.cleaned_data.get("duration_months")
        if all(period):
            service_rows.period = period
            if visits is not None:
                visits.period = period
        valid = all([valid, payments.is_valid(), service_rows.is_valid(), visits is None or visits.is_valid()])
        if valid:
            with transaction.atomic():
                contract = form.save(commit=False)
                if is_new:
                    contract.created_by = request.user
                contract.save()
                payments.save()
                if not is_new:
                    visits.save()
                for row in service_rows.kept():
                    services.plan_service(contract, row.cleaned_data["service_type"], row.cleaned_data["start_date"],
                                          row.cleaned_data["visits"])
                if on_save:
                    on_save(contract)
            messages.success(request, _("Contract %(no)s saved.") % {"no": contract.number})
            return redirect(contract)
    return render(request, "service_contracts/contract_form.html", {
        "form": form, "payments": payments, "services": service_rows, "visits": visits,
        "contract": None if is_new else contract,
        "customer_details": {c.pk: c.details() for c in form.fields["customer"].queryset}})


@login_required
@permission_required("service_contracts.add_servicecontract", raise_exception=True)
def contract_create(request):
    return edit_contract(request, ServiceContract(), {
        "customer": request.GET.get("customer"), "start_date": timezone.localdate()})


@login_required
@permission_required("service_contracts.change_servicecontract", raise_exception=True)
def contract_update(request, pk):
    contract = get_object_or_404(ServiceContract, pk=pk)
    if contract.is_cancelled:
        messages.error(request, _("This contract is cancelled."))
        return redirect(contract)
    return edit_contract(request, contract)


# --- actions: each is one POST, then back to the contract (or on to what was created) --------------

def _run(request, contract, action, done=""):
    """Run `action`; show its error, or go to what it created."""
    try:
        created = action()
    except ValidationError as exc:
        messages.error(request, " ".join(exc.messages))
        return redirect(contract)
    if done:
        messages.success(request, done)
    return redirect(created or contract)


def _form_errors(request, contract, form):
    messages.error(request, " ".join(
        f"{form.fields[name].label or ''} {' '.join(errors)}".strip() for name, errors in form.errors.items()))
    return redirect(contract)


@require_POST
@login_required
@permission_required("service_contracts.change_servicecontract", raise_exception=True)
def contract_extend(request, pk):
    contract = get_object_or_404(ServiceContract, pk=pk)
    form = ExtendForm(request.POST)
    if not form.is_valid():
        return _form_errors(request, contract, form)
    return _run(request, contract, lambda: services.extend(contract, **form.cleaned_data), _("Contract extended."))


@require_POST
@login_required
@permission_required("service_contracts.add_servicecontract", raise_exception=True)
def contract_renew(request, pk):
    contract = get_object_or_404(ServiceContract, pk=pk)
    try:
        new = services.renew(contract, request.user)
    except ValidationError as exc:
        messages.error(request, " ".join(exc.messages))
        return redirect(contract)
    messages.success(request, _("Contract %(no)s created for the next period. Check the dates and amounts.")
                     % {"no": new.number})
    if request.user.has_perm("service_contracts.change_servicecontract"):
        return redirect("service_contracts:update", new.pk)
    return redirect(new)


@require_POST
@login_required
@permission_required("service_contracts.change_servicecontract", raise_exception=True)
def contract_cancel(request, pk):
    contract = get_object_or_404(ServiceContract, pk=pk)
    return _run(request, contract, lambda: services.cancel(contract, request.POST.get("reason", "")),
                _("Contract cancelled."))


@require_POST
@login_required
@permission_required(["service_contracts.view_servicecontract", "jobs.add_job"], raise_exception=True)
def visit_job(request, pk):
    visit = get_object_or_404(Visit.objects.select_related("contract"), pk=pk)
    return _run(request, visit.contract, lambda: services.create_job(visit, request.user),
                _("Job created. Assign the technicians."))


@require_POST
@login_required
@permission_required("service_contracts.change_servicecontract", raise_exception=True)
def visit_complete(request, pk):
    visit = get_object_or_404(Visit.objects.select_related("contract"), pk=pk)
    form = VisitDoneForm(request.POST)
    if not form.is_valid():
        messages.error(request, " ".join(form.errors["date"]))
        return redirect(visit.contract)
    return _run(request, visit.contract, lambda: services.complete_visit(visit, form.cleaned_data["date"]),
                _("Visit completed."))


@require_POST
@login_required
@permission_required("service_contracts.change_servicecontract", raise_exception=True)
def visit_reopen(request, pk):
    visit = get_object_or_404(Visit.objects.select_related("contract"), pk=pk)
    return _run(request, visit.contract, lambda: services.reopen_visit(visit))


@require_POST
@login_required
@permission_required(["service_contracts.view_servicecontract", "invoicing.add_invoice"], raise_exception=True)
def payment_invoice(request, pk):
    payment = get_object_or_404(ContractPayment.objects.select_related("contract"), pk=pk)
    return _run(request, payment.contract, lambda: services.create_invoice(payment, request.user),
                _("Draft invoice created. Check it, then issue it."))
