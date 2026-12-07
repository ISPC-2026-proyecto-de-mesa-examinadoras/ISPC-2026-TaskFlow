from rest_framework import serializers

from .models import Tarea


class TareaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tarea
        fields = ['id', 'titulo', 'descripcion', 'completada', 'fecha_creacion', 'usuario']
        # El dueño lo pone el servidor con el usuario que hace el pedido, no el cliente.
        read_only_fields = ['usuario']
