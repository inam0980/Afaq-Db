"""Visits keep their service code; it now points into the services list (same column)."""

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('jobs', '0006_job_service_type_from_list'),
        ('service_contracts', '0005_remove_servicecontract_service_type'),
    ]

    operations = [
        migrations.AlterField(
            model_name='historicalvisit',
            name='service_type',
            field=models.ForeignKey(blank=True, db_column='service_type', db_constraint=False, null=True, on_delete=django.db.models.deletion.DO_NOTHING, related_name='+', to='jobs.servicetype', to_field='code', verbose_name='service'),
        ),
        migrations.AlterField(
            model_name='visit',
            name='service_type',
            field=models.ForeignKey(db_column='service_type', on_delete=django.db.models.deletion.PROTECT, related_name='+', to='jobs.servicetype', to_field='code', verbose_name='service'),
        ),
    ]
