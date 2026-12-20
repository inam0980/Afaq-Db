"""Deliberate bugs for tools/break_check.py: (title, file, original, broken)."""

M = "quotations/models.py"
S = "quotations/services.py"
F = "quotations/forms.py"
V = "quotations/views.py"
D = "quotations/templates/quotations/quotation_detail.html"


def _without_permission(codename, view):
    guard = f'@permission_required("quotations.{codename}", raise_exception=True)\ndef {view}'
    return guard, f"def {view}"


MUTATIONS = [
    # --- model ---
    ("New number at every save", M, "        if not self.number:\n", "        if True:\n"),
    ("Valid-until before the date accepted", M, "self.valid_until < self.issue_date:", "False:"),
    ("Valid for one day refused", M, "self.valid_until < self.issue_date:", "self.valid_until <= self.issue_date:"),
    ("Last valid day counts as expired", M, "return self.valid_until < timezone.localdate()",
     "return self.valid_until <= timezone.localdate()"),
    ("List: last valid day counts as expired", M, "valid_until__lt=today", "valid_until__lte=today"),
    ("List: expired offers shown as waiting", M, "status=Quotation.Status.SENT, valid_until__gte=today", "status=Quotation.Status.SENT"),
    ("List: old accepted quotations shown as expired", M,
     "return self.filter(status=Quotation.Status.SENT, valid_until__lt=today)", "return self.filter(valid_until__lt=today)"),
    ("Accepted quotation expires", M, "State.EXPIRED if self.status == self.Status.SENT and self.is_outdated",
     "State.EXPIRED if self.is_outdated"),
    ("Not searchable by the Arabic customer name", M, "\n                           | Q(customer__name_ar__icontains=term))", ")"),
    ("Result ignores the contract", M, "return self.job or self.contract or self.invoice", "return self.job or self.invoice"),
    ("Result ignores the invoice", M, "return self.job or self.contract or self.invoice", "return self.job or self.contract"),
    # --- workflow ---
    ("Steps in any order", S, "    if quotation.status not in allowed:", "    if False:"),
    ("Draft can be accepted", S, "    quotation = _lock(quotation, S.SENT)\n    _not_outdated",
     "    quotation = _lock(quotation, S.SENT, S.DRAFT)\n    _not_outdated"),
    ("Empty quotation sent", S, "    if quotation.total <= 0:", "    if False:"),
    ("Expired quotation used", S, "    if quotation.is_outdated:", "    if False:"),
    ("Expired quotation accepted", S, "    quotation = _lock(quotation, S.SENT)\n    _not_outdated(quotation)\n",
     "    quotation = _lock(quotation, S.SENT)\n"),
    ("Rejected without a reason", S, "    if not reason:", "    if False:"),
    ("Reject reason lost", S, "return _set(quotation, S.REJECTED, reason)", "return _set(quotation, S.REJECTED)"),
    ("Used quotation revised", S, "S.REJECTED)\n    _unused(quotation)\n", "S.REJECTED)\n"),
    ("Rejected quotation cannot be revised", S, "_lock(quotation, S.SENT, S.ACCEPTED, S.REJECTED)",
     "_lock(quotation, S.SENT, S.ACCEPTED)"),
    # --- results ---
    ("Quotation used before it is accepted", S, "    if quotation.status != S.ACCEPTED:", "    if False:"),
    ("Quotation used twice", S, "    if quotation.result:", "    if False:"),
    ("0% line billed with 15% through a job", S, "    if standard_vat_only and", "    if False and"),
    ("Job: 0% line not checked", S, "    quotation = _take(quotation, standard_vat_only=True)\n    work",
     "    quotation = _take(quotation)\n    work"),
    ("Invoice refused for a 0% line", S, "    quotation = _take(quotation)\n    today",
     "    quotation = _take(quotation, standard_vat_only=True)\n    today"),
    ("Job priced including VAT", S, "quoted_amount=quotation.subtotal", "quoted_amount=quotation.total"),
    ("Job without the list of work", S, '{"no": quotation.number}, *work])', '{"no": quotation.number}])'),
    ("Job without the site address", S, "site_address=quotation.site_address, quoted", "quoted"),
    ("Invoice loses the discount", S, "discount=line.discount, vat_rate", "vat_rate"),
    ("Invoice loses the unit", S, "unit=line.unit, quantity", "quantity"),
    ("Invoice loses the VAT rate", S, ", vat_rate=line.vat_rate)", ")"),
    ("Invoice totals not calculated", S, "quotation.invoice = recalculate(invoice)", "quotation.invoice = invoice"),
    ("Invoice does not name the quotation", S, '        notes=_("Quotation %(no)s") % {"no": quotation.number}, created_by',
     "        created_by"),
    ("Contract not linked", S, "    quotation.contract = contract\n", ""),
    ("Contract made twice", S, "    quotation = _take(quotation, standard_vat_only=True)\n    quotation.contract",
     "    quotation.contract"),
    # --- form and views ---
    ("Quotation without lines saved", F, "min_num=1, validate_min=True", "min_num=1"),
    ("Inactive customers offered", F, "customers = Customer.objects.active()", "customers = Customer.objects.all()"),
    ("Inactive customer lost on edit", F, "        if self.instance.pk:\n", "        if False:\n"),
    ("Totals not calculated on save", V, "            recalculate(quotation)\n", ""),
    ("Lines not saved", V, "            lines.save()\n", ""),
    ("Offer valid for one day by default", V, "dt.timedelta(days=VALID_DAYS)", "dt.timedelta(days=1)"),
    ("Sent quotation edited", V, "    if not quotation.is_draft:", "    if False:"),
    ("State filter ignored", V, "        qs = qs.in_state(state)\n", "        pass\n"),
    ("Customer details missing on the form", V, '{c.pk: c.details() for c in form.fields["customer"].queryset}', "{}"),
    ("Contract form shows the total with VAT", V, '"total": quotation.subtotal', '"total": quotation.total'),
    ("Contract saved without the quotation", V,
     "on_save=lambda contract: services.link_contract(quotation, contract))", "on_save=None)"),
    ("Contract form opens for any quotation", V, "        services.check_usable(quotation, standard_vat_only=True)\n", ""),
    ("List without permission", V, *_without_permission("view_quotation", "quotation_list")),
    ("Page without permission", V, *_without_permission("view_quotation", "quotation_detail")),
    ("Create without permission", V, *_without_permission("add_quotation", "quotation_create")),
    ("Edit without permission", V, *_without_permission("change_quotation", "quotation_update")),
    ("Actions without permission", V, *_without_permission("change_quotation", "quotation_action")),
    ("Job without the job permission", V, '["quotations.view_quotation", "jobs.add_job"]', '["quotations.view_quotation"]'),
    ("Invoice without the invoice permission", V, '["quotations.view_quotation", "invoicing.add_invoice"]',
     '["quotations.view_quotation"]'),
    ("Contract without the contract permission", V,
     '["quotations.view_quotation", "service_contracts.add_servicecontract"]', '["quotations.view_quotation"]'),
    ("Status changed by a GET", V,
     '@require_POST\n@login_required\n@permission_required("quotations.change_quotation"',
     '@login_required\n@permission_required("quotations.change_quotation"'),
    # --- pages ---
    ("Viewer sees the buttons", D, "    {% if perms.quotations.change_quotation %}\n      {% if quotation.state", "    {% if True %}\n      {% if quotation.state"),
    ("Used quotation offers the choices again", D, '{% if quotation.state == "accepted" and not quotation.result %}',
     '{% if quotation.state == "accepted" %}'),
    ("Sent quotation printed as a draft", D, "{% if quotation.is_draft %}", "{% if True %}"),
    ("Menu link for everyone", "templates/base.html",
     "{% if perms.quotations.view_quotation %}\n      <a", "{% if True %}\n      <a"),
    ("Menu section not highlighted", "core/context_processors.py", '    ("quotations", None): "quotations",\n', ""),
    ("Contract link runs outside the form", "service_contracts/views.py",
     "                if on_save:\n                    on_save(contract)\n", ""),
]
