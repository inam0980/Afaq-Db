"""The services that used to be fixed in the code become the first rows of the services list."""

from django.db import migrations

SERVICES = [
    ("ac", "AC maintenance", "صيانة التكييف"),
    ("plumbing", "Plumbing", "السباكة"),
    ("electrical", "Electrical", "الكهرباء"),
    ("painting", "Painting", "الدهانات"),
    ("carpentry", "Carpentry", "النجارة"),
    ("cleaning", "Cleaning", "التنظيف"),
]
OTHER = ("other", "Other", "أخرى")
LAST = 1000                      # "Other" stays at the end; services the users add come before it


def seed(apps, schema_editor):
    ServiceType = apps.get_model("jobs", "ServiceType")
    for position, (code, name_en, name_ar) in enumerate(SERVICES, start=1):
        ServiceType.objects.update_or_create(code=code, defaults={
            "name_en": name_en, "name_ar": name_ar, "position": position * 10})
    code, name_en, name_ar = OTHER
    ServiceType.objects.update_or_create(code=code, defaults={"name_en": name_en, "name_ar": name_ar,
                                                              "position": LAST})


def unseed(apps, schema_editor):
    apps.get_model("jobs", "ServiceType").objects.filter(code__in=[s[0] for s in [*SERVICES, OTHER]]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("jobs", "0004_service_types"),
    ]

    operations = [
        migrations.RunPython(seed, unseed),
    ]
