"""Jobs keep their service code; the code now points into the services list (same column, no data change)."""

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("jobs", "0005_seed_service_types"),
    ]

    operations = [
        migrations.AlterField(
            model_name='historicaljob',
            name='service_type',
            field=models.ForeignKey(blank=True, db_column='service_type', db_constraint=False, null=True, on_delete=django.db.models.deletion.DO_NOTHING, related_name='+', to='jobs.servicetype', to_field='code', verbose_name='service'),
        ),
        migrations.AlterField(
            model_name='job',
            name='service_type',
            field=models.ForeignKey(db_column='service_type', on_delete=django.db.models.deletion.PROTECT, related_name='+', to='jobs.servicetype', to_field='code', verbose_name='service'),
        ),
    ]
