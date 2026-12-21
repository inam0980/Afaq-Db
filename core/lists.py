"""Lists page: the short lists the users keep themselves (services, expense categories, departments).

Each list has an English and an Arabic name per row, and an internal code made from the English name once. Rows
are never deleted here (old records use them): a row that is no longer needed is hidden (unticked "active").
"""

from dataclasses import dataclass

from django import forms
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils.translation import gettext as _
from django.utils.translation import gettext_lazy

from core.codes import unique_code
from expenses.models import ExpenseCategory
from hr.models import Department
from jobs.models import ServiceType


@dataclass(frozen=True)
class Kind:
    slug: str
    model: type
    title: str
    new_title: str
    help: str
    icon: str
    fallback: str                                       # code when the English name has no letters

    def perm(self, action: str) -> str:
        meta = self.model._meta
        return f"{meta.app_label}.{action}_{meta.model_name}"

    @property
    def has_active(self) -> bool:
        return any(f.name == "is_active" for f in self.model._meta.fields)


KINDS = {kind.slug: kind for kind in (
    Kind("services", ServiceType, gettext_lazy("Services"), gettext_lazy("New service"),
         gettext_lazy("Offered on jobs, service contracts and quotations."), "wrench", "service"),
    Kind("expense-categories", ExpenseCategory, gettext_lazy("Expense categories"), gettext_lazy("New expense category"),
         gettext_lazy("Offered on expenses."), "receipt", "category"),
    Kind("departments", Department, gettext_lazy("Departments"), gettext_lazy("New department"),
         gettext_lazy("Offered on employees."), "building", "department"),
)}


def _kind(slug: str) -> Kind:
    try:
        return KINDS[slug]
    except KeyError:
        raise Http404 from None


def _form_class(kind: Kind):
    return forms.modelform_factory(kind.model, fields=["name_en", "name_ar", *(["is_active"] if kind.has_active else [])],
                                   widgets={"name_ar": forms.TextInput(attrs={"dir": "rtl"})})


@login_required
def lists(request):
    user = request.user
    shown = [
        {"kind": kind, "rows": kind.model._default_manager.all(), "can_add": user.has_perm(kind.perm("add")),
         "can_change": user.has_perm(kind.perm("change"))}
        for kind in KINDS.values()
        if user.has_perm(kind.perm("add")) or user.has_perm(kind.perm("change"))
    ]
    if not shown:
        raise PermissionDenied
    return render(request, "core/lists.html", {"lists": shown, "nav_section": "lists"})


@login_required
def list_add(request, kind):
    return _edit(request, _kind(kind), None)


@login_required
def list_edit(request, kind, pk):
    kind = _kind(kind)
    return _edit(request, kind, get_object_or_404(kind.model, pk=pk))


def _edit(request, kind: Kind, row):
    if not request.user.has_perm(kind.perm("change" if row else "add")):
        raise PermissionDenied
    form = _form_class(kind)(request.POST or None, instance=row)
    if request.method == "POST" and form.is_valid():
        row = form.save(commit=False)
        if not row.code:
            row.code = unique_code(kind.model, row.name_en, fallback=kind.fallback)
        row.save()
        messages.success(request, _("Saved."))
        return redirect(reverse("core:lists") + "#" + kind.slug)
    return render(request, "core/list_form.html", {"form": form, "kind": kind, "row": row, "nav_section": "lists"})
