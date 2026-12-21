"""The service now lives on each visit.

The default added first is only there so that going back can re-create the column for existing contracts
(0004 then copies each contract's first visit's service back)."""

from django.db import migrations, models

CHOICES = [("ac", "AC maintenance"), ("plumbing", "Plumbing"), ("electrical", "Electrical"), ("painting", "Painting"),
           ("carpentry", "Carpentry"), ("cleaning", "Cleaning"), ("other", "Other")]


class Migration(migrations.Migration):

    dependencies = [
        ("service_contracts", "0004_copy_service_to_visits"),
    ]

    operations = [
        migrations.AlterField(
            model_name="servicecontract",
            name="service_type",
            field=models.CharField(choices=CHOICES, default="other", max_length=20, verbose_name="service"),
        ),
        migrations.AlterField(
            model_name="historicalservicecontract",
            name="service_type",
            field=models.CharField(choices=CHOICES, default="other", max_length=20, verbose_name="service"),
        ),
        migrations.RemoveField(model_name="servicecontract", name="service_type"),
        migrations.RemoveField(model_name="historicalservicecontract", name="service_type"),
    ]
