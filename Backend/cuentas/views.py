from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Perfil


def error(mensajes):
    """Arma la respuesta 400 con el formato {'detail': 'texto'} que ya lee el frontend."""
    if not isinstance(mensajes, str):
        mensajes = ' '.join(mensajes)
    return Response({'detail': mensajes}, status=status.HTTP_400_BAD_REQUEST)


def validar_email_y_contrasena(email, password, user):
    """Devuelve la lista de errores (vacía si está todo bien)."""
    errores = []
    if email:
        try:
            validate_email(email)
        except ValidationError:
            errores.append('El email no tiene un formato válido.')
    if password:
        try:
            validate_password(password, user=user)
        except ValidationError as exc:
            errores.extend(exc.messages)
    return errores


def rol_de(user):
    """Lee el rol del usuario. Si no tiene perfil, devuelve NORMAL sin escribir nada."""
    # Se consulta la tabla directamente para no usar un perfil viejo guardado en memoria.
    rol = Perfil.objects.filter(usuario=user).values_list('rol', flat=True).first()
    return Perfil.NORMAL if rol is None else rol


def leer_rol(valor):
    """Convierte el rol recibido a 1 o 2. Devuelve (rol, None) o (None, mensaje_de_error)."""
    try:
        rol = int(valor)
    except (TypeError, ValueError):
        rol = None
    if rol not in (Perfil.ADMIN, Perfil.NORMAL):
        return None, 'El rol tiene que ser 1 (administrador) o 2 (normal).'
    return rol, None


def es_ultimo_admin(user):
    return rol_de(user) == Perfil.ADMIN and Perfil.objects.filter(rol=Perfil.ADMIN).count() <= 1


def usuario_a_dict(user):
    return {
        'id': user.id,
        'usuario': user.username,
        'nombre': user.first_name,
        'email': user.email,
        'rol': rol_de(user),
    }


class LoginView(APIView):
    def post(self, request):
        usuario = request.data.get('usuario', '')
        contrasena = request.data.get('contrasena', '')
        user = authenticate(username=usuario, password=contrasena)
        if user is None:
            return error('Usuario o contraseña incorrectos.')
        return Response({
            'id': user.id,
            'usuario': user.username,
            'nombre': user.first_name or user.username,
            'rol': rol_de(user),
        })


class RegistroView(APIView):
    def post(self, request):
        username = (request.data.get('usuario') or '').strip()
        password = request.data.get('contrasena') or ''
        nombre = (request.data.get('nombre') or '').strip()
        email = (request.data.get('email') or '').strip()
        if not username or not password or not nombre:
            return error('El usuario, el nombre y la contraseña son obligatorios.')
        if User.objects.filter(username=username).exists():
            return error('Ese usuario ya existe.')
        errores = validar_email_y_contrasena(email, password, User(username=username, first_name=nombre, email=email))
        if errores:
            return error(errores)
        try:
            # Usuario y perfil se crean juntos: si falla uno, no se guarda ninguno.
            with transaction.atomic():
                user = User.objects.create_user(
                    username=username,
                    password=password,
                    first_name=nombre,
                    email=email,
                )
                Perfil.objects.create(usuario=user, rol=Perfil.NORMAL)
        except IntegrityError:
            return error('Ese usuario ya existe.')
        return Response({
            'id': user.id,
            'usuario': user.username,
            'nombre': user.first_name or user.username,
            'rol': Perfil.NORMAL,
        }, status=status.HTTP_201_CREATED)


class UsuarioListView(APIView):
    def get(self, request):
        usuarios = User.objects.order_by('id')
        return Response([usuario_a_dict(user) for user in usuarios])

    def post(self, request):
        username = (request.data.get('usuario') or '').strip()
        password = request.data.get('contrasena') or ''
        nombre = (request.data.get('nombre') or '').strip()
        email = (request.data.get('email') or '').strip()
        if not username or not password:
            return error('El usuario y la contraseña son obligatorios.')
        if User.objects.filter(username=username).exists():
            return error('Ese usuario ya existe.')
        rol, error_rol = leer_rol(request.data.get('rol') or Perfil.NORMAL)
        if error_rol:
            return error(error_rol)
        errores = validar_email_y_contrasena(email, password, User(username=username, first_name=nombre, email=email))
        if errores:
            return error(errores)
        try:
            with transaction.atomic():
                user = User.objects.create_user(
                    username=username,
                    password=password,
                    first_name=nombre,
                    email=email,
                )
                Perfil.objects.create(usuario=user, rol=rol)
        except IntegrityError:
            return error('Ese usuario ya existe.')
        return Response(usuario_a_dict(user), status=status.HTTP_201_CREATED)


class UsuarioDetailView(APIView):
    def get(self, request, pk):
        return Response(usuario_a_dict(get_object_or_404(User, pk=pk)))

    def put(self, request, pk):
        with transaction.atomic():
            user = get_object_or_404(User.objects.select_for_update(), pk=pk)
            datos = request.data

            # Solo se cambian los campos que vienen en el pedido.
            if 'usuario' in datos:
                username = (datos.get('usuario') or '').strip()
                if not username:
                    return error('El usuario no puede quedar vacío.')
                if User.objects.exclude(pk=user.pk).filter(username=username).exists():
                    return error('Ese usuario ya existe.')
                user.username = username
            if 'nombre' in datos:
                user.first_name = (datos.get('nombre') or '').strip()
            if 'email' in datos:
                user.email = (datos.get('email') or '').strip()
            password = datos.get('contrasena') or ''

            errores = validar_email_y_contrasena(user.email, password, user)
            if errores:
                return error(errores)
            if password:
                user.set_password(password)

            if 'rol' in datos:
                nuevo_rol, error_rol = leer_rol(datos['rol'])
                if error_rol:
                    return error(error_rol)
            else:
                nuevo_rol = rol_de(user)
            if nuevo_rol != Perfil.ADMIN and es_ultimo_admin(user):
                # Todavía no se guardó nada, así que no queda ningún cambio a medias.
                return error('Tiene que quedar al menos un administrador.')

            user.save()
            perfil, _ = Perfil.objects.get_or_create(usuario=user, defaults={'rol': nuevo_rol})
            if perfil.rol != nuevo_rol:
                perfil.rol = nuevo_rol
                perfil.save(update_fields=['rol'])
        return Response(usuario_a_dict(user))

    def delete(self, request, pk):
        if User.objects.count() <= 1:
            return error('Tiene que quedar al menos un usuario.')
        user = get_object_or_404(User, pk=pk)
        if es_ultimo_admin(user):
            return error('Tiene que quedar al menos un administrador.')
        user.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
