from django.db import migrations


def asignar_a_kevin(apps, schema_editor):
    """Las tareas que no tienen dueño (las 3 de ejemplo de la consigna) pasan a ser de kevin."""
    User = apps.get_model('auth', 'User')
    Tarea = apps.get_model('tareas', 'Tarea')

    sin_duenio = Tarea.objects.filter(usuario__isnull=True)
    if not sin_duenio.exists():
        return
    kevin = User.objects.filter(username='kevin').first()
    if kevin is None:
        # cuentas.0004 ya crea a kevin; esto es solo por si alguien lo borró.
        kevin = User.objects.create(username='kevin', first_name='Kevin', password='!')
    sin_duenio.update(usuario=kevin)


class Migration(migrations.Migration):

    dependencies = [
        ('tareas', '0003_tarea_usuario'),
        ('cuentas', '0004_cuentas_de_prueba'),
    ]

    operations = [
        # Al revertir no se hace nada: la columna se borra en la migración anterior.
        migrations.RunPython(asignar_a_kevin, migrations.RunPython.noop),
    ]
