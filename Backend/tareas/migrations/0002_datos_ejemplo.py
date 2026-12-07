from datetime import date

from django.db import migrations


DATOS = [
    (1, 'Configurar entorno', 'Instalar Django y DRF', True, date(2026, 6, 1)),
    (2, 'Crear modelo Tarea', 'Definir campos y migrar', True, date(2026, 6, 2)),
    (3, 'Consumir API en Angular', 'Listar tareas en pantalla', False, date(2026, 6, 3)),
]


def cargar_tareas(apps, schema_editor):
    Tarea = apps.get_model('tareas', 'Tarea')
    for pk, titulo, descripcion, completada, fecha in DATOS:
        Tarea.objects.create(
            id=pk,
            titulo=titulo,
            descripcion=descripcion,
            completada=completada,
        )
        Tarea.objects.filter(pk=pk).update(fecha_creacion=fecha)


def borrar_tareas(apps, schema_editor):
    Tarea = apps.get_model('tareas', 'Tarea')
    Tarea.objects.filter(pk__in=[1, 2, 3]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('tareas', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(cargar_tareas, borrar_tareas),
    ]
