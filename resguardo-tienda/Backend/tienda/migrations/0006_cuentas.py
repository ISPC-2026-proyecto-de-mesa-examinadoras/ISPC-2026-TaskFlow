from django.db import migrations


CUENTAS = [
    ('ana', 'ana123', 'Ana', 'ana@taskflow.local'),
    ('lucas', 'lucas123', 'Lucas', 'lucas@taskflow.local'),
    ('maria', 'maria123', 'María', 'maria@taskflow.local'),
]


def cargar(apps, schema_editor):
    from django.contrib.auth.models import User

    for username, password, nombre, email in CUENTAS:
        if not User.objects.filter(username=username).exists():
            User.objects.create_user(
                username=username,
                password=password,
                first_name=nombre,
                email=email,
            )


def revertir(apps, schema_editor):
    from django.contrib.auth.models import User

    User.objects.filter(username__in=[cuenta[0] for cuenta in CUENTAS]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('tienda', '0005_compra'),
        ('auth', '0012_alter_user_first_name_max_length'),
    ]

    operations = [
        migrations.RunPython(cargar, revertir),
    ]
