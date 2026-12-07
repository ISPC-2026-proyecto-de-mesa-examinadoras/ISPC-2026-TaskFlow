from django.db import migrations


IMAGENES = {
    'Cuaderno universitario': '/image/cuaderno.jpg',
    'Lapicera gel': '/image/lapicera.jpg',
    'Mouse inalámbrico': '/image/mouse.jpg',
    'Auriculares': '/image/auriculares.jpg',
    'Mochila': '/image/mochila.jpg',
    'Botella térmica': '/image/botella.jpg',
}


def cargar(apps, schema_editor):
    Producto = apps.get_model('tienda', 'Producto')
    for nombre, imagen in IMAGENES.items():
        Producto.objects.filter(nombre=nombre).update(imagen=imagen)

    from django.contrib.auth.models import User

    if not User.objects.filter(username='kevin').exists():
        User.objects.create_user(
            username='kevin',
            password='taskflow123',
            first_name='Kevin',
            email='kevin@taskflow.local',
        )


def revertir(apps, schema_editor):
    Producto = apps.get_model('tienda', 'Producto')
    Producto.objects.filter(nombre__in=IMAGENES.keys()).update(imagen='')
    from django.contrib.auth.models import User

    User.objects.filter(username='kevin').delete()


class Migration(migrations.Migration):

    dependencies = [
        ('tienda', '0003_producto_imagen'),
        ('auth', '0012_alter_user_first_name_max_length'),
    ]

    operations = [
        migrations.RunPython(cargar, revertir),
    ]
