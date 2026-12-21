"""The services the company offers: a list the users keep themselves (Lists page), no longer fixed in the code."""

import pytest
from django.db.models import ProtectedError
from django.utils import translation

from jobs.forms import JobForm
from jobs.models import ServiceType
from jobs.tests.factories import JobFactory

pytestmark = pytest.mark.django_db


def test_the_former_fixed_services_are_in_the_list_with_arabic_names():
    rows = [(s.code, s.name_en, s.name_ar) for s in ServiceType.objects.all()]
    assert rows == [
        ("ac", "AC maintenance", "صيانة التكييف"), ("plumbing", "Plumbing", "السباكة"),
        ("electrical", "Electrical", "الكهرباء"), ("painting", "Painting", "الدهانات"),
        ("carpentry", "Carpentry", "النجارة"), ("cleaning", "Cleaning", "التنظيف"), ("other", "Other", "أخرى")]
    assert all(s.is_active for s in ServiceType.objects.all())


def test_a_service_shows_in_the_language_of_the_page():
    plumbing = ServiceType.objects.get(code="plumbing")
    with translation.override("ar"):
        assert str(plumbing) == "السباكة"
    with translation.override("en"):
        assert str(plumbing) == "Plumbing"


def test_a_new_service_gets_a_code_from_its_english_name():
    service = ServiceType.objects.create(name_en="Pest control", name_ar="مكافحة الحشرات")
    assert service.code == "pest-control"


def test_codes_stay_unique_and_short():
    first = ServiceType.objects.create(name_en="Pest control", name_ar="أ")
    second = ServiceType.objects.create(name_en="Pest  Control!", name_ar="ب")
    long = ServiceType.objects.create(name_en="Swimming pool and water tank cleaning", name_ar="ج")
    assert (first.code, second.code) == ("pest-control", "pest-control-2")
    assert len(long.code) <= 20 and long.code.startswith("swimming-pool")


def test_a_name_without_latin_letters_still_gets_a_code():
    assert ServiceType.objects.create(name_en="!!!", name_ar="د").code == "service"


def test_renaming_keeps_the_code():
    service = ServiceType.objects.get(code="ac")
    service.name_en = "Air conditioning"
    service.save()
    service.refresh_from_db()
    assert (service.code, service.name_en) == ("ac", "Air conditioning")


def test_new_services_come_before_other():
    ServiceType.objects.create(name_en="Pest control", name_ar="أ")
    assert list(ServiceType.objects.values_list("code", flat=True))[-2:] == ["pest-control", "other"]


def test_usable_hides_inactive_services_but_keeps_the_current_one():
    ServiceType.objects.filter(code="painting").update(is_active=False)
    assert "painting" not in ServiceType.objects.usable().values_list("code", flat=True)
    assert "painting" in ServiceType.objects.usable("painting").values_list("code", flat=True)


def test_a_used_service_cannot_be_deleted():
    JobFactory(service_type="plumbing")
    with pytest.raises(ProtectedError):
        ServiceType.objects.get(code="plumbing").delete()


def test_changes_are_kept_in_the_history():
    service = ServiceType.objects.create(name_en="Pest control", name_ar="مكافحة الحشرات")
    service.is_active = False
    service.save()
    assert [h.is_active for h in service.history.all()] == [False, True]


def test_new_job_form_offers_only_active_services():
    ServiceType.objects.filter(code="painting").update(is_active=False)
    codes = [value for value, _label in JobForm().fields["service_type"].choices if value]
    assert "painting" not in codes and "pest-control" not in codes and codes[0] == "ac"


def test_editing_a_job_keeps_its_hidden_service():
    job = JobFactory(service_type="painting")
    ServiceType.objects.filter(code="painting").update(is_active=False)
    codes = [str(value) for value, _label in JobForm(instance=job).fields["service_type"].choices if value]
    assert "painting" in codes and "carpentry" in codes


def test_a_job_saved_with_a_new_service(client_with_perms):
    from customers.tests.factories import CustomerFactory
    from django.urls import reverse
    ServiceType.objects.create(name_en="Pest control", name_ar="مكافحة الحشرات")
    client = client_with_perms("add_job", "view_job", "view_customer", "view_employee")
    response = client.post(reverse("jobs:create"), {
        "customer": CustomerFactory().pk, "service_type": "pest-control", "title": "Kitchen", "priority": "normal"})
    assert response.status_code == 302
    from jobs.models import Job
    assert Job.objects.get().service_type.name_ar == "مكافحة الحشرات"


def test_job_list_filter_offers_the_services_of_the_list(client_with_perms):
    from django.urls import reverse
    ServiceType.objects.create(name_en="Pest control", name_ar="مكافحة الحشرات")
    html = client_with_perms("view_job").get(reverse("jobs:list")).content.decode()
    assert '<option value="pest-control"' in html and '<option value="ac"' in html
