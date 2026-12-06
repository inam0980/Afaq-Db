from django.db import migrations

from contracts.default_clauses import CLAUSES


def install(apps, schema_editor):
    ContractClause = apps.get_model("contracts", "ContractClause")
    if ContractClause.objects.exists():
        return
    ContractClause.objects.bulk_create(
        ContractClause(section=section, order=order * 10, text_en=en, text_ar=ar)
        for order, (section, en, ar) in enumerate(CLAUSES, start=1))


class Migration(migrations.Migration):
    dependencies = [("contracts", "0001_initial")]
    operations = [migrations.RunPython(install, migrations.RunPython.noop)]
