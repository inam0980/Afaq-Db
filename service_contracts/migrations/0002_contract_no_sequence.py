from django.db import migrations

from service_contracts.models import CONTRACT_NO_SEQUENCE


class Migration(migrations.Migration):
    """Concurrency-safe contract numbers (SC-00001, SC-00002, ...)."""

    dependencies = [
        ("service_contracts", "0001_initial"),
    ]

    operations = [
        migrations.RunSQL(
            sql=f"CREATE SEQUENCE IF NOT EXISTS {CONTRACT_NO_SEQUENCE} START 1;",
            reverse_sql=f"DROP SEQUENCE IF EXISTS {CONTRACT_NO_SEQUENCE};",
        ),
    ]
