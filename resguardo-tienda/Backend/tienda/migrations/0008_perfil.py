from django.db import migrations, models
import django.db.models.deletion


def cargar(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    Perfil = apps.get_model('tienda', 'Perfil')
    for user in User.objects.all():
        rol = 1 if user.username == 'kevin' else 2
        Perfil.objects.get_or_create(usuario_id=user.id, defaults={'rol': rol})


def revertir(apps, schema_editor):
    Perfil = apps.get_model('tienda', 'Perfil')
    Perfil.objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ('tienda', '0007_compra_usuario'),
        ('auth', '0012_alter_user_first_name_max_length'),
    ]

    operations = [
        migrations.CreateModel(
            name='Perfil',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('rol', models.PositiveSmallIntegerField(default=2)),
                (
                    'usuario',
                    models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='perfil', to='auth.user'),
                ),
            ],
        ),
        migrations.RunPython(cargar, revertir),
    ]
