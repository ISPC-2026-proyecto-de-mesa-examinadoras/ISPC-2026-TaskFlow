from django.db import models


class Perfil(models.Model):
    ADMIN = 1
    NORMAL = 2
    ROLES = (
        (ADMIN, 'Administrador'),
        (NORMAL, 'Normal'),
    )

    usuario = models.OneToOneField('auth.User', on_delete=models.CASCADE, related_name='perfil')
    rol = models.PositiveSmallIntegerField(choices=ROLES, default=NORMAL)

    class Meta:
        db_table = 'tienda_perfil'

    def __str__(self):
        return f'{self.usuario.username} rol {self.rol}'
