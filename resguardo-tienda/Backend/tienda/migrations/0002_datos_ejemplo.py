from django.db import migrations


PRODUCTOS = [
    ('Cuaderno universitario', 'Hojas rayadas y tapa dura.', '4500.00', 20, 'Útiles'),
    ('Lapicera gel', 'Tinta negra, punta fina.', '1200.00', 50, 'Útiles'),
    ('Mouse inalámbrico', 'Conexión USB, uso diario.', '15900.00', 12, 'Tecnología'),
    ('Auriculares', 'Sonido estéreo con micrófono.', '22900.00', 8, 'Tecnología'),
    ('Mochila', 'Compartimento para notebook.', '34900.00', 6, 'Accesorios'),
    ('Botella térmica', 'Mantiene la temperatura 12 horas.', '18900.00', 15, 'Accesorios'),
]


def cargar_productos(apps, schema_editor):
    Producto = apps.get_model('tienda', 'Producto')
    if Producto.objects.exists():
        return
    for nombre, descripcion, precio, stock, categoria in PRODUCTOS:
        Producto.objects.create(
            nombre=nombre,
            descripcion=descripcion,
            precio=precio,
            stock=stock,
            categoria=categoria,
        )


def borrar_productos(apps, schema_editor):
    Producto = apps.get_model('tienda', 'Producto')
    Producto.objects.filter(nombre__in=[item[0] for item in PRODUCTOS]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('tienda', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(cargar_productos, borrar_productos),
    ]
