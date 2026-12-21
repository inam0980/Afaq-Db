import datetime as dt

from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.core.exceptions import ValidationError
from django.core.paginator import Paginator
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.translation import gettext as _
from django.views.decorators.http import require_POST

from invoicing.services import printed_totals, recalculate
from invoicing.views import company_details
from quotations import services
from quotations.forms import QuotationForm, QuotationLineFormSet, QuotationServiceFormSet
from quotations.models import VALID_DAYS, Quotation, State
from service_contracts.models import ServiceContract
from service_contracts.views import edit_contract

PER_PAGE = 50


@login_required
@permission_required("quotations.view_quotation", raise_exception=True)
def quotation_list(request):
    qs = Quotation.objects.select_related("customer")
    state, q = request.GET.get("state", ""), request.GET.get("q", "").strip()
    if state in State.values:
        qs = qs.in_state(state)
    params = request.GET.copy()
    number = params.pop("page", [None])[-1]
    return render(request, "quotations/quotation_list.html", {
        "quotations": Paginator(qs.search(q), PER_PAGE).get_page(number), "query": params.urlencode(),
        "states": State.choices, "f": {"state": state, "q": q}})


@login_required
@permission_required("quotations.view_quotation", raise_exception=True)
def quotation_detail(request, pk):
    quotation = get_object_or_404(
        Quotation.objects.select_related("customer", "job", "contract", "invoice"), pk=pk)
    lines = list(quotation.lines.all())
    return render(request, "quotations/quotation_detail.html", {
        "quotation": quotation, "lines": lines, "services": quotation.services.all(), "company": company_details(),
        **printed_totals(lines)})


def _edit(request, quotation, initial=None):
    is_new = quotation.pk is None
    form = QuotationForm(request.POST or None, instance=quotation, initial=initial)
    lines = QuotationLineFormSet(request.POST or None, instance=quotation, prefix="lines")
    service_rows = QuotationServiceFormSet(request.POST or None, instance=quotation, prefix="services")
    if request.method == "POST" and form.is_valid() and lines.is_valid() and (
            not form.instance.is_contract or _months(service_rows, form).is_valid()):
        with transaction.atomic():
            quotation = form.save(commit=False)
            if is_new:
                quotation.created_by = request.user
            if quotation.is_contract:
                quotation.service_type = None              # each row has its own
            else:
                quotation.duration_months = None
            quotation.save()
            lines.save()
            if quotation.is_contract:
                service_rows.save()
            else:
                quotation.services.all().delete()
            recalculate(quotation)
        messages.success(request, _("Draft saved."))
        return redirect(quotation)
    return render(request, "quotations/quotation_form.html", {
        "form": form, "lines": lines, "services": service_rows, "quotation": None if is_new else quotation,
        "customer_details": {c.pk: c.details() for c in form.fields["customer"].queryset}})


def _months(service_rows, form):
    service_rows.months = form.cleaned_data.get("duration_months")
    return service_rows


@login_required
@permission_required("quotations.add_quotation", raise_exception=True)
def quotation_create(request):
    today = timezone.localdate()
    return _edit(request, Quotation(), {
        "customer": request.GET.get("customer"), "issue_date": today,
        "valid_until": today + dt.timedelta(days=VALID_DAYS)})


@login_required
@permission_required("quotations.change_quotation", raise_exception=True)
def quotation_update(request, pk):
    quotation = get_object_or_404(Quotation, pk=pk)
    if not quotation.is_draft:
        messages.error(request, _("Only a draft can be edited. Use Revise first."))
        return redirect(quotation)
    return _edit(request, quotation)


_ACTIONS = {
    "send": lambda quotation, post: services.send(quotation),
    "accept": lambda quotation, post: services.accept(quotation),
    "reject": lambda quotation, post: services.reject(quotation, post.get("reason", "")),
    "revise": lambda quotation, post: services.revise(quotation),
}


@require_POST
@login_required
@permission_required("quotations.change_quotation", raise_exception=True)
def quotation_action(request, pk, action):
    quotation = get_object_or_404(Quotation, pk=pk)
    try:
        quotation = _ACTIONS[action](quotation, request.POST)
    except ValidationError as exc:
        messages.error(request, " ".join(exc.messages))
    return redirect("quotations:update" if action == "revise" and quotation.is_draft else "quotations:detail", pk)


def _create(request, pk, create, done):
    quotation = get_object_or_404(Quotation, pk=pk)
    try:
        created = create(quotation, request.user)
    except ValidationError as exc:
        messages.error(request, " ".join(exc.messages))
        return redirect(quotation)
    messages.success(request, done)
    return redirect(created)


@require_POST
@login_required
@permission_required(["quotations.view_quotation", "jobs.add_job"], raise_exception=True)
def quotation_job(request, pk):
    return _create(request, pk, services.create_job, _("Job created. Set the date and the technicians."))


@require_POST
@login_required
@permission_required(["quotations.view_quotation", "invoicing.add_invoice"], raise_exception=True)
def quotation_invoice(request, pk):
    return _create(request, pk, services.create_invoice, _("Draft invoice created. Check it, then issue it."))


@login_required
@permission_required(["quotations.view_quotation", "service_contracts.add_servicecontract"], raise_exception=True)
def quotation_contract(request, pk):
    """The new-contract form, filled in from the quotation; the user adds the visits and payments."""
    quotation = get_object_or_404(Quotation, pk=pk)
    try:
        services.check_usable(quotation, standard_vat_only=True)
        start = quotation.contract_start or timezone.localdate()
        if quotation.is_contract:
            planned = [{"service_type": s.service_type_id, "start_date": s.start_date, "visits": s.visits}
                       for s in quotation.services.all()]
        else:
            planned = [{"service_type": quotation.service_type_id, "start_date": start, "visits": 4}]
        return edit_contract(
            request, ServiceContract(),
            {"customer": quotation.customer_id, "title": quotation.title, "total": quotation.subtotal,
             "site_address": quotation.site_address, "notes": quotation.notes, "start_date": start,
             "duration_months": quotation.duration_months or 12},
            on_save=lambda contract: services.link_contract(quotation, contract), services_initial=planned)
    except ValidationError as exc:
        messages.error(request, " ".join(exc.messages))
        return redirect(quotation)
