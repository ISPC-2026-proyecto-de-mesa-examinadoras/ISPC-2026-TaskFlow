import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('tareas', '0004_asignar_tareas_a_kevin'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        # Todas las tareas ya tienen dueño (0004), así que la columna puede ser obligatoria.
        migrations.AlterField(
            model_name='tarea',
            name='usuario',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                related_name='tareas',
                to=settings.AUTH_USER_MODEL,
            ),
        ),
    ]
