from django.db import models


class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    categoria = models.CharField(max_length=50, blank=True)
    imagen = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.nombre


class Compra(models.Model):
    comprador = models.CharField(max_length=100)
    usuario = models.ForeignKey(
        'auth.User',
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        related_name='compras',
    )
    total = models.DecimalField(max_digits=12, decimal_places=2)
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Compra {self.id} - {self.comprador}'


class Perfil(models.Model):
    ADMIN = 1
    NORMAL = 2
    usuario = models.OneToOneField('auth.User', on_delete=models.CASCADE, related_name='perfil')
    rol = models.PositiveSmallIntegerField(default=NORMAL)

    def __str__(self):
        return f'{self.usuario.username} rol {self.rol}'


class ItemCompra(models.Model):
    compra = models.ForeignKey(Compra, related_name='items', on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    nombre = models.CharField(max_length=100)
    cantidad = models.PositiveIntegerField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f'{self.nombre} x {self.cantidad}'
