from django.contrib.auth import authenticate
from django.db import IntegrityError
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Perfil


class LoginView(APIView):
    def post(self, request):
        usuario = request.data.get('usuario', '')
        contrasena = request.data.get('contrasena', '')
        user = authenticate(username=usuario, password=contrasena)
        if user is None:
            return Response(
                {'detail': 'Usuario o contraseña incorrectos.'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        return Response({
            'id': user.id,
            'usuario': user.username,
            'nombre': user.first_name or user.username,
            'rol': rol_de(user),
        })


class RegistroView(APIView):
    def post(self, request):
        from django.contrib.auth.models import User

        username = (request.data.get('usuario') or '').strip()
        password = request.data.get('contrasena') or ''
        nombre = (request.data.get('nombre') or '').strip()
        email = (request.data.get('email') or '').strip()
        if not username or not password or not nombre:
            return Response(
                {'detail': 'El usuario, el nombre y la contraseña son obligatorios.'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        if User.objects.filter(username=username).exists():
            return Response({'detail': 'Ese usuario ya existe.'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            user = User.objects.create_user(
                username=username,
                password=password,
                first_name=nombre,
                email=email,
            )
        except IntegrityError:
            return Response({'detail': 'Ese usuario ya existe.'}, status=status.HTTP_400_BAD_REQUEST)
        guardar_rol(user, Perfil.NORMAL)
        return Response({
            'id': user.id,
            'usuario': user.username,
            'nombre': user.first_name or user.username,
            'rol': Perfil.NORMAL,
        }, status=status.HTTP_201_CREATED)


def rol_de(user):
    perfil, _ = Perfil.objects.get_or_create(usuario=user, defaults={'rol': Perfil.NORMAL})
    return perfil.rol


def guardar_rol(user, valor):
    try:
        rol = int(valor)
    except (TypeError, ValueError):
        rol = Perfil.NORMAL
    if rol not in (Perfil.ADMIN, Perfil.NORMAL):
        rol = Perfil.NORMAL
    perfil, _ = Perfil.objects.get_or_create(usuario=user, defaults={'rol': Perfil.NORMAL})
    if perfil.rol == Perfil.ADMIN and rol == Perfil.NORMAL and Perfil.objects.filter(rol=Perfil.ADMIN).count() <= 1:
        return None
    perfil.rol = rol
    perfil.save(update_fields=['rol'])
    return rol


def usuario_a_dict(user):
    return {
        'id': user.id,
        'usuario': user.username,
        'nombre': user.first_name,
        'email': user.email,
        'rol': rol_de(user),
    }


class UsuarioListView(APIView):
    def get(self, request):
        from django.contrib.auth.models import User

        usuarios = User.objects.order_by('id')
        return Response([usuario_a_dict(user) for user in usuarios])

    def post(self, request):
        from django.contrib.auth.models import User

        username = (request.data.get('usuario') or '').strip()
        password = request.data.get('contrasena') or ''
        nombre = (request.data.get('nombre') or '').strip()
        email = (request.data.get('email') or '').strip()
        if not username or not password:
            return Response(
                {'detail': 'El usuario y la contraseña son obligatorios.'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        if User.objects.filter(username=username).exists():
            return Response({'detail': 'Ese usuario ya existe.'}, status=status.HTTP_400_BAD_REQUEST)
        user = User.objects.create_user(
            username=username,
            password=password,
            first_name=nombre,
            email=email,
        )
        if guardar_rol(user, request.data.get('rol') or Perfil.NORMAL) is None:
            return Response(
                {'detail': 'Tiene que quedar al menos un administrador.'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        return Response(usuario_a_dict(user), status=status.HTTP_201_CREATED)


class UsuarioDetailView(APIView):
    def get(self, request, pk):
        from django.contrib.auth.models import User

        return Response(usuario_a_dict(get_object_or_404(User, pk=pk)))

    def put(self, request, pk):
        from django.contrib.auth.models import User

        user = get_object_or_404(User, pk=pk)
        username = (request.data.get('usuario') or user.username).strip()
        if User.objects.exclude(pk=user.pk).filter(username=username).exists():
            return Response({'detail': 'Ese usuario ya existe.'}, status=status.HTTP_400_BAD_REQUEST)
        user.username = username
        user.first_name = (request.data.get('nombre') or '').strip()
        user.email = (request.data.get('email') or '').strip()
        password = request.data.get('contrasena') or ''
        if password:
            user.set_password(password)
        user.save()
        if guardar_rol(user, request.data.get('rol') or rol_de(user)) is None:
            return Response(
                {'detail': 'Tiene que quedar al menos un administrador.'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        return Response(usuario_a_dict(user))

    def delete(self, request, pk):
        from django.contrib.auth.models import User

        if User.objects.count() <= 1:
            return Response(
                {'detail': 'Tiene que quedar al menos un usuario.'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        user = get_object_or_404(User, pk=pk)
        if rol_de(user) == Perfil.ADMIN and Perfil.objects.filter(rol=Perfil.ADMIN).count() <= 1:
            return Response(
                {'detail': 'Tiene que quedar al menos un administrador.'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        user.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
