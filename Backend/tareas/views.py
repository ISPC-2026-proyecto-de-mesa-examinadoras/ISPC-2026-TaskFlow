from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Tarea
from .serializers import TareaSerializer


def usuario_del_pedido(request):
    """Devuelve el usuario cuyo id viene en el encabezado X-Usuario-Id, o None."""
    valor = request.headers.get('X-Usuario-Id', '')
    if not str(valor).isdigit():
        return None
    return User.objects.filter(pk=int(valor)).first()


def tareas_propias(user):
    """Solo las tareas del usuario que hace el pedido, sea normal o administrador."""
    return Tarea.objects.filter(usuario=user)


def sin_usuario():
    return Response(
        {'detail': 'Tenés que iniciar sesión para usar tus tareas.'},
        status=status.HTTP_401_UNAUTHORIZED,
    )


class TareaListView(APIView):
    def get(self, request):
        user = usuario_del_pedido(request)
        if user is None:
            return sin_usuario()
        serializer = TareaSerializer(tareas_propias(user), many=True)
        return Response(serializer.data)

    def post(self, request):
        user = usuario_del_pedido(request)
        if user is None:
            return sin_usuario()
        serializer = TareaSerializer(data=request.data)
        if serializer.is_valid():
            # El dueño lo pone el servidor: siempre es el usuario que hace el pedido.
            serializer.save(usuario=user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TareaDetailView(APIView):
    # Buscar la tarea solo entre las propias hace que, si es de otro usuario, responda 404.
    def get(self, request, pk):
        user = usuario_del_pedido(request)
        if user is None:
            return sin_usuario()
        tarea = get_object_or_404(tareas_propias(user), pk=pk)
        return Response(TareaSerializer(tarea).data)

    def put(self, request, pk):
        user = usuario_del_pedido(request)
        if user is None:
            return sin_usuario()
        tarea = get_object_or_404(tareas_propias(user), pk=pk)
        serializer = TareaSerializer(tarea, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        user = usuario_del_pedido(request)
        if user is None:
            return sin_usuario()
        tarea = get_object_or_404(tareas_propias(user), pk=pk)
        tarea.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
