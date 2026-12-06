"""Work contract workflow: draft -> pending -> approved (or rejected -> edited -> pending again)."""

import re

from django.core.exceptions import ValidationError
from django.db import transaction
from django.db.models import Q
from django.utils import timezone, translation
from django.utils.translation import gettext as _
from hijridate import Gregorian

from contracts.models import Contract, ContractClause
from payroll.models import SalaryStructure

S = Contract.Status


def hijri(date) -> str:
    """Umm al-Qura date, as printed next to the Gregorian one."""
    return Gregorian.fromdate(date).to_hijri().isoformat().replace("-", "/")


def initial_for(employee, on_date) -> dict:
    """Form values copied from the employee record and the salary in force."""
    data = {"employee": employee, "name_en": employee.full_name, "position_en": employee.job_title}
    for field in ("name_ar", "nationality", "date_of_birth", "id_number", "id_expiry", "passport_no", "mobile", "email"):
        data[field] = getattr(employee, field)
    salary = SalaryStructure.objects.current_for(employee, on_date)
    if salary:
        data.update({field: getattr(salary, field) for field in ("basic", "housing", "transport", "other")})
    return data


# --- wording --------------------------------------------------------------------------

def _render_clauses(contract) -> list[dict]:
    values = {"position_en": contract.position_en, "position_ar": contract.position_ar,
              "start": f"{contract.start_date:%d/%m/%Y}",
              "end": f"{contract.end_date:%d/%m/%Y}" if contract.end_date else "—",
              "probation": str(contract.probation_days), "total": f"{contract.total:,.2f}",
              **{f: f"{getattr(contract, f):,.2f}" for f in ("basic", "housing", "transport", "other")}}

    def fill(text):
        return re.sub(r"\{(\w+)\}", lambda m: values.get(m[1], m[0]), text)

    by_section = {}
    for clause in ContractClause.objects.filter(is_active=True).order_by("order", "pk"):
        by_section.setdefault(clause.section, []).append(clause)
    sections = []
    for section in ContractClause.Section:
        if section.value not in by_section:
            continue
        no = len(sections) + 1
        with translation.override("en"):
            title_en = str(section.label)
        with translation.override("ar"):
            title_ar = str(section.label)
        sections.append({"no": no, "title_en": title_en, "title_ar": title_ar, "clauses": [
            {"no": f"{no}-{i}", "en": fill(c.text_en), "ar": fill(c.text_ar)}
            for i, c in enumerate(by_section[section.value], start=1)]})
    return sections


def clauses_for(contract) -> list[dict]:
    """The frozen wording of an approved contract, otherwise today's clauses."""
    return contract.clauses if contract.clauses is not None else _render_clauses(contract)


# --- workflow -------------------------------------------------------------------------

def _check_overlap(contract):
    same_person = Q()
    for field in ("employee", "id_number", "passport_no"):
        if getattr(contract, field):
            same_person |= Q(**{field: getattr(contract, field)})
    others = Contract.objects.filter(same_person, status=S.APPROVED).exclude(pk=contract.pk).filter(
        Q(end_date__isnull=True) | Q(end_date__gte=contract.start_date))
    if contract.end_date:
        others = others.filter(start_date__lte=contract.end_date)
    other = others.first()
    if other:
        raise ValidationError(_("This person already has contract %(no)s in the same period.") % {"no": other.number})


def _move(contract, allowed, change) -> Contract:
    """Lock, check the current status, apply `change(current)`, save, refresh the caller's object."""
    with transaction.atomic():
        current = Contract.objects.select_for_update().get(pk=contract.pk)
        if current.status not in allowed:
            raise ValidationError(_("This is not possible for a contract with status “%(status)s”.")
                                  % {"status": current.get_status_display()})
        change(current)
        current.save()
    contract.refresh_from_db()
    return contract


def _reason(note) -> str:
    if not note.strip():
        raise ValidationError(_("Give a reason."))
    return note.strip()[:200]


def _decide(contract, user, status, note=""):
    contract.status, contract.decided_by, contract.decided_at = status, user, timezone.now()
    contract.decision_note = note


def submit(contract, user) -> Contract:
    def change(c):
        c.full_clean()
        _check_overlap(c)
        c.status, c.submitted_by, c.submitted_at = S.PENDING, user, timezone.now()
        c.decided_by, c.decided_at, c.decision_note = None, None, ""
    return _move(contract, (S.DRAFT, S.REJECTED), change)


def approve(contract, user) -> Contract:
    def change(c):
        if user.pk in (c.created_by_id, c.submitted_by_id):
            raise ValidationError(_("You cannot approve a contract you prepared yourself."))
        _check_overlap(c)
        c.clauses, c.issued_on = _render_clauses(c), timezone.localdate()
        _decide(c, user, S.APPROVED)
    return _move(contract, (S.PENDING,), change)


def reject(contract, user, note) -> Contract:
    return _move(contract, (S.PENDING,), lambda c: _decide(c, user, S.REJECTED, _reason(note)))


def cancel(contract, user, note) -> Contract:
    return _move(contract, (S.DRAFT, S.PENDING, S.REJECTED, S.APPROVED),
                 lambda c: _decide(c, user, S.CANCELLED, _reason(note)))
