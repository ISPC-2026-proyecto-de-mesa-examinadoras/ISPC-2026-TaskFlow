from django.db import models


class Perfil(models.Model):
    ADMIN = 1
    NORMAL = 2
    usuario = models.OneToOneField('auth.User', on_delete=models.CASCADE, related_name='perfil')
    rol = models.PositiveSmallIntegerField(default=NORMAL)

    class Meta:
        managed = False
        db_table = 'tienda_perfil'

    def __str__(self):
        return f'{self.usuario.username} rol {self.rol}'
