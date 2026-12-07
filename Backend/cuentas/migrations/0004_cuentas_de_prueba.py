from django.contrib.auth.hashers import make_password
from django.db import migrations


# Las mismas cuentas que figuran en el README y en la pantalla de login.
CUENTAS = [
    # usuario, contraseña, nombre, rol (1 = administrador, 2 = normal)
    ('kevin', 'taskflow123', 'Kevin', 1),
    ('ana', 'ana123', 'Ana', 2),
    ('lucas', 'lucas123', 'Lucas', 2),
    ('maria', 'maria123', 'Maria', 2),
]


def crear_cuentas_de_prueba(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    Perfil = apps.get_model('cuentas', 'Perfil')

    for username, password, nombre, rol in CUENTAS:
        user = User.objects.filter(username=username).first()
        if user is None:
            # Si la cuenta no existe, se crea con la contraseña ya cifrada.
            user = User.objects.create(
                username=username,
                first_name=nombre,
                password=make_password(password),
            )
        # Si ya existía, no se toca su contraseña.
        Perfil.objects.get_or_create(usuario=user, defaults={'rol': rol})

    # Usuarios viejos que hayan quedado sin perfil (por el error de la tabla faltante).
    for user in User.objects.filter(perfil__isnull=True):
        Perfil.objects.create(usuario=user, rol=2)


class Migration(migrations.Migration):

    dependencies = [
        ('cuentas', '0003_alter_perfil_rol'),
    ]

    operations = [
        # Al revertir no se borran usuarios: podrían tener datos propios.
        migrations.RunPython(crear_cuentas_de_prueba, migrations.RunPython.noop),
    ]
