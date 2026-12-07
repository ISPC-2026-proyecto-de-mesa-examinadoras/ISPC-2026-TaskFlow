from django.db import migrations


def crear_tabla_perfil(apps, schema_editor):
    """Crea la tabla tienda_perfil solo si todavía no existe.

    - Base nueva: la tabla no existe y se crea.
    - Base vieja (donde la había creado la app tienda): ya existe y no se toca,
      así se conservan los perfiles y roles que ya estaban cargados.
    """
    tablas = schema_editor.connection.introspection.table_names()
    if 'tienda_perfil' in tablas:
        return
    Perfil = apps.get_model('cuentas', 'Perfil')
    schema_editor.create_model(Perfil)


class Migration(migrations.Migration):

    dependencies = [
        ('cuentas', '0001_initial'),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            # En el estado de migraciones, Perfil pasa a ser administrado por Django.
            state_operations=[
                migrations.AlterModelOptions(
                    name='perfil',
                    options={'db_table': 'tienda_perfil'},
                ),
            ],
            # En la base, se crea la tabla solo si falta.
            database_operations=[
                migrations.RunPython(crear_tabla_perfil, migrations.RunPython.noop),
            ],
        ),
    ]
