"""Quotations without a service ("" until now) get NULL, so the column can point into the services list."""

from django.db import migrations


def blank_to_null(apps, schema_editor):
    for name in ("Quotation", "HistoricalQuotation"):
        apps.get_model("quotations", name).objects.filter(service_type="").update(service_type=None)


def null_to_blank(apps, schema_editor):
    for name in ("Quotation", "HistoricalQuotation"):
        apps.get_model("quotations", name).objects.filter(service_type__isnull=True).update(service_type="")


class Migration(migrations.Migration):

    dependencies = [
        ("quotations", "0004_service_type_nullable"),
    ]

    operations = [
        migrations.RunPython(blank_to_null, null_to_blank),
    ]
