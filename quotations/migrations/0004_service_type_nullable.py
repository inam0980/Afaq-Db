"""A quotation for a service contract has no single service: store NULL instead of "" (next migration)."""

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("quotations", "0003_contract_quotations"),
    ]

    operations = [
        migrations.AlterField(
            model_name="quotation",
            name="service_type",
            field=models.CharField(blank=True, null=True, max_length=20, verbose_name="service"),
        ),
        migrations.AlterField(
            model_name="historicalquotation",
            name="service_type",
            field=models.CharField(blank=True, null=True, max_length=20, verbose_name="service"),
        ),
    ]
