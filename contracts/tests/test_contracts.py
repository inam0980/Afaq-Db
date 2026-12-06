"""Work contracts: rules, approval workflow, clause snapshot, prefill and Hijri date."""

import datetime as dt
from decimal import Decimal as D

import pytest
from django.core.exceptions import ValidationError
from django.utils import timezone

from contracts import services
from contracts.models import Contract, ContractClause
from contracts.tests.factories import ContractFactory, UserFactory
from hr.tests.factories import EmployeeFactory
from payroll.models import SalaryStructure

pytestmark = pytest.mark.django_db
S = Contract.Status


def approved(**kwargs):
    contract = ContractFactory(**kwargs)
    services.submit(contract, contract.created_by)
    return services.approve(contract, UserFactory())


# --- model rules --------------------------------------------------------------------

def test_number_and_total():
    contract = ContractFactory()
    assert contract.number == f"CON-{contract.pk:05d}"
    assert contract.total == D("2800")
    assert str(contract) == f"{contract.number} - Test Candidate"


@pytest.mark.parametrize("field, changes", [
    ("end_date", {"end_date": dt.date(2020, 1, 1)}),
    ("end_date", {"end_date": None}),                                  # non-Saudi: fixed term only
    ("id_number", {"id_number": "1234567890"}),                        # national ID for an Indian
    ("passport_no", {"id_number": "", "passport_no": ""}),             # no identity document at all
    ("date_of_birth", {"date_of_birth": dt.date(2099, 1, 1)}),
    ("probation_days", {"probation_days": 181}),
    ("basic", {"basic": D("0")}),
    ("relative_details", {"has_relative": True}),
    ("name_ar", {"name_ar": ""}),
    ("position_ar", {"position_ar": ""}),
])
def test_invalid_contracts(field, changes):
    with pytest.raises(ValidationError) as exc:
        ContractFactory.build(created_by=UserFactory(), **changes).full_clean()
    assert field in exc.value.message_dict


def test_valid_variants():
    user = UserFactory()
    ContractFactory.build(created_by=user).full_clean()
    ContractFactory.build(created_by=user, id_number="", passport_no="P123").full_clean()   # still abroad
    ContractFactory.build(created_by=user, nationality="SA", id_number="1234567890", end_date=None).full_clean()
    ContractFactory.build(created_by=user, probation_days=180).full_clean()


# --- prefill ------------------------------------------------------------------------

def test_prefill_from_employee_and_current_salary():
    emp = EmployeeFactory(first_name="Rahul", last_name="Sharma", name_ar="راهول", job_title="Plumber", mobile="0551234567")
    today = timezone.localdate()
    SalaryStructure.objects.create(employee=emp, effective_from=today - dt.timedelta(days=400), basic=D("1800"))
    SalaryStructure.objects.create(employee=emp, effective_from=today - dt.timedelta(days=30), basic=D("2500"),
                                   housing=D("600"), transport=D("250"), other=D("100"))
    data = services.initial_for(emp, today)
    assert (data["name_en"], data["name_ar"], data["position_en"]) == ("Rahul Sharma", "راهول", "Plumber")
    assert data["id_number"] == emp.id_number and data["mobile"] == "0551234567"
    assert (data["basic"], data["housing"], data["transport"], data["other"]) == (D("2500"), D("600"), D("250"), D("100"))
    assert data["employee"] == emp


def test_prefill_without_salary():
    assert "basic" not in services.initial_for(EmployeeFactory(), timezone.localdate())


# --- workflow -----------------------------------------------------------------------

def test_submit_and_approve():
    contract, manager = ContractFactory(), UserFactory()
    services.submit(contract, contract.created_by)
    assert contract.status == S.PENDING and contract.submitted_at
    services.approve(contract, manager)
    assert contract.status == S.APPROVED
    assert contract.decided_by == manager and contract.decided_at
    assert contract.issued_on == timezone.localdate()


def test_creator_and_submitter_cannot_approve():
    contract, submitter = ContractFactory(), UserFactory()
    services.submit(contract, submitter)
    for user in (contract.created_by, submitter):
        with pytest.raises(ValidationError, match="yourself"):
            services.approve(contract, user)
    assert Contract.objects.get().status == S.PENDING


def test_reject_needs_a_reason_and_can_be_resubmitted():
    contract = ContractFactory()
    services.submit(contract, contract.created_by)
    with pytest.raises(ValidationError, match="reason"):
        services.reject(contract, UserFactory(), "  ")
    services.reject(contract, UserFactory(), "Wrong salary")
    assert contract.status == S.REJECTED and contract.decision_note == "Wrong salary" and contract.is_editable
    services.submit(contract, contract.created_by)
    assert contract.status == S.PENDING and contract.decision_note == ""


def test_cancel_needs_a_reason():
    contract = approved()
    with pytest.raises(ValidationError, match="reason"):
        services.cancel(contract, UserFactory(), "")
    services.cancel(contract, UserFactory(), "Candidate withdrew")
    assert contract.status == S.CANCELLED and not contract.is_editable


@pytest.mark.parametrize("action", ["submit", "approve", "reject"])
def test_finished_contracts_cannot_move(action):
    contract, args = approved(), ()
    if action == "reject":
        args = ("note",)
    with pytest.raises(ValidationError, match="not possible"):
        getattr(services, action)(contract, UserFactory(), *args)


def test_cancelled_contract_cannot_be_cancelled_again():
    contract = services.cancel(approved(), UserFactory(), "x")
    with pytest.raises(ValidationError, match="not possible"):
        services.cancel(contract, UserFactory(), "again")


def test_only_draft_and_rejected_are_editable():
    assert [s for s in S.values if Contract(status=s).is_editable] == [S.DRAFT, S.REJECTED]


def test_overlapping_contract_for_the_same_person_is_refused():
    first = approved(id_number="2700000001")
    same = dict(id_number="2700000001")
    overlap = ContractFactory(start_date=first.end_date, end_date=first.end_date + dt.timedelta(days=300), **same)
    with pytest.raises(ValidationError, match=first.number):
        services.submit(overlap, overlap.created_by)
    after = ContractFactory(start_date=first.end_date + dt.timedelta(days=1),
                            end_date=first.end_date + dt.timedelta(days=300), **same)
    services.submit(after, after.created_by)
    services.submit(ContractFactory(), UserFactory())                            # somebody else
    services.cancel(first, UserFactory(), "ended early")
    services.submit(overlap, overlap.created_by)                                 # free again


def test_overlap_by_employee_and_by_passport():
    emp = EmployeeFactory()
    approved(employee=emp, id_number=emp.id_number)
    with pytest.raises(ValidationError, match="CON-"):
        services.submit(ContractFactory(employee=emp, id_number="", passport_no="NEW1"), UserFactory())
    approved(id_number="", passport_no="PX9")
    with pytest.raises(ValidationError, match="CON-"):
        services.submit(ContractFactory(id_number="", passport_no="PX9"), UserFactory())


def test_people_without_iqama_do_not_clash_with_each_other():
    approved(id_number="", passport_no="A1")
    services.submit(ContractFactory(id_number="", passport_no="A2"), UserFactory())


def test_open_ended_contract_blocks_later_ones():
    first = approved(nationality="SA", id_number="1700000001", end_date=None)
    later = ContractFactory(nationality="SA", id_number="1700000001", end_date=None,
                            start_date=first.start_date + dt.timedelta(days=3000))
    with pytest.raises(ValidationError, match=first.number):
        services.submit(later, later.created_by)


def test_overlap_is_checked_again_on_approval():
    a, b = ContractFactory(id_number="2700000009"), ContractFactory(id_number="2700000009")
    services.submit(a, a.created_by)
    services.submit(b, b.created_by)                         # nothing approved yet
    services.approve(a, UserFactory())
    with pytest.raises(ValidationError, match=a.number):
        services.approve(b, UserFactory())


def test_status_filters():
    today = timezone.localdate()
    soon = approved(start_date=today - dt.timedelta(days=700), end_date=today + dt.timedelta(days=60))
    approved(end_date=today + dt.timedelta(days=61))
    approved(start_date=today - dt.timedelta(days=700), end_date=today - dt.timedelta(days=1))      # already over
    ContractFactory(end_date=today + dt.timedelta(days=10))                                       # draft
    assert list(Contract.objects.ending_within(60)) == [soon]
    assert list(Contract.objects.search("technician candidate " + soon.number)) == [soon]


# --- clauses ------------------------------------------------------------------------

def test_default_clauses_are_bilingual_and_installed():
    clauses = ContractClause.objects.all()
    assert clauses.count() >= 20
    assert all(c.text_en.strip() and c.text_ar.strip() for c in clauses)
    assert {c.section for c in clauses} == set(ContractClause.Section.values)


def test_clauses_are_numbered_per_section_and_filled_in():
    ContractClause.objects.all().delete()
    C, Sec = ContractClause.objects.create, ContractClause.Section
    C(section=Sec.SALARY, order=1, text_en="Total {total} SAR, basic {basic}", text_ar="المجموع {total}")
    C(section=Sec.SERVICE, order=2, text_en="second", text_ar="ثاني")
    C(section=Sec.SERVICE, order=1, text_en="Works as {position_en}", text_ar="يعمل {position_ar}")
    C(section=Sec.SERVICE, order=0, text_en="off", text_ar="off", is_active=False)
    sections = services.clauses_for(ContractFactory.build())
    assert [s["no"] for s in sections] == [1, 2]
    assert [(c["no"], c["en"]) for c in sections[0]["clauses"]] == [("1-1", "Works as AC Technician"), ("1-2", "second")]
    assert sections[0]["clauses"][0]["ar"] == "يعمل فني تكييف"
    assert sections[1]["clauses"][0]["en"] == "Total 2,800.00 SAR, basic 2,000.00"
    assert sections[0]["title_en"] == "Service (work)" and sections[0]["title_ar"] == "الخدمة (العمل)"


def test_unknown_braces_and_open_end_are_harmless():
    ContractClause.objects.all().delete()
    ContractClause.objects.create(section="duration", order=1, text_en="{start} to {end} {oops} {", text_ar="x")
    contract = ContractFactory.build(start_date=dt.date(2026, 12, 2), end_date=None)
    assert services.clauses_for(contract)[0]["clauses"][0]["en"] == "02/12/2026 to — {oops} {"


def test_approved_contract_keeps_its_clauses():
    contract = approved()
    before = services.clauses_for(contract)
    ContractClause.objects.update(text_en="changed later")
    contract.refresh_from_db()
    assert services.clauses_for(contract) == before
    assert "changed later" in str(services.clauses_for(ContractFactory()))


def test_hijri_date_matches_the_company_sample():
    assert services.hijri(dt.date(2026, 12, 2)) == "1448/06/22"


def test_invalid_draft_cannot_be_sent():
    contract = ContractFactory()
    Contract.objects.filter(pk=contract.pk).update(end_date=contract.start_date)      # e.g. edited in the database
    with pytest.raises(ValidationError):
        services.submit(contract, contract.created_by)
    assert Contract.objects.get(pk=contract.pk).status == S.DRAFT
