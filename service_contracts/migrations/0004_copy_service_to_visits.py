"""Visits (and their history) take the service of their contract."""

from django.db import migrations
from django.db.models import OuterRef, Subquery


def copy_service(apps, schema_editor):
    contract = apps.get_model("service_contracts", "ServiceContract")
    service = Subquery(contract.objects.filter(pk=OuterRef("contract_id")).values("service_type")[:1])
    for name in ("Visit", "HistoricalVisit"):
        apps.get_model("service_contracts", name).objects.filter(
            contract_id__in=contract.objects.values("pk")).update(service_type=service)


def copy_back(apps, schema_editor):
    """Going back: a contract takes the service of its first visit."""
    contract = apps.get_model("service_contracts", "ServiceContract")
    visit = apps.get_model("service_contracts", "Visit")
    first = visit.objects.filter(contract_id=OuterRef("pk")).order_by("planned_date", "pk").values("service_type")[:1]
    contract.objects.filter(visits__isnull=False).update(service_type=Subquery(first))


class Migration(migrations.Migration):

    dependencies = [
        ("service_contracts", "0003_visit_service_type"),
    ]

    operations = [
        migrations.RunPython(copy_service, copy_back),
    ]
