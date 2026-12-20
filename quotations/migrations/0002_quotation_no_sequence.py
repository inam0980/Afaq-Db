from django.db import migrations

from quotations.models import QUOTATION_NO_SEQUENCE


class Migration(migrations.Migration):
    """Concurrency-safe quotation numbers (QT-00001, QT-00002, ...)."""

    dependencies = [
        ("quotations", "0001_initial"),
    ]

    operations = [
        migrations.RunSQL(
            sql=f"CREATE SEQUENCE IF NOT EXISTS {QUOTATION_NO_SEQUENCE} START 1;",
            reverse_sql=f"DROP SEQUENCE IF EXISTS {QUOTATION_NO_SEQUENCE};",
        ),
    ]
