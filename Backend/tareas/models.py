from django.db import models


class Tarea(models.Model):
    titulo = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    completada = models.BooleanField(default=False)
    fecha_creacion = models.DateField(auto_now_add=True)
    usuario = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE,
        related_name='tareas',
    )

    def __str__(self):
        return self.titulo
