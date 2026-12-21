"""Each visit gets its own service, so one contract can hold several services.

Steps in separate migrations (PostgreSQL does not alter a table with pending trigger events):
0003 adds the column, 0004 copies the contract's service to its visits, 0005 drops the contract's column."""

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("service_contracts", "0002_contract_no_sequence"),
    ]

    operations = [
        migrations.AddField(
            model_name="visit",
            name="service_type",
            field=models.CharField(choices=[('ac', 'AC maintenance'), ('plumbing', 'Plumbing'), ('electrical', 'Electrical'), ('painting', 'Painting'), ('carpentry', 'Carpentry'), ('cleaning', 'Cleaning'), ('other', 'Other')], default="other", max_length=20, verbose_name="service"),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name="historicalvisit",
            name="service_type",
            field=models.CharField(choices=[('ac', 'AC maintenance'), ('plumbing', 'Plumbing'), ('electrical', 'Electrical'), ('painting', 'Painting'), ('carpentry', 'Carpentry'), ('cleaning', 'Cleaning'), ('other', 'Other')], default="other", max_length=20, verbose_name="service"),
            preserve_default=False,
        ),
    ]
