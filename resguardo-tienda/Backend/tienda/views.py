from django.contrib.auth import authenticate
from django.db import transaction
from django.db.models import ProtectedError
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Compra, ItemCompra, Perfil, Producto
from .serializers import ProductoSerializer


class ProductoListView(APIView):
    def get(self, request):
        productos = Producto.objects.all()
        serializer = ProductoSerializer(productos, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ProductoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductoDetailView(APIView):
    def get(self, request, pk):
        producto = get_object_or_404(Producto, pk=pk)
        return Response(ProductoSerializer(producto).data)

    def put(self, request, pk):
        producto = get_object_or_404(Producto, pk=pk)
        serializer = ProductoSerializer(producto, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        producto = get_object_or_404(Producto, pk=pk)
        try:
            producto.delete()
        except ProtectedError:
            return Response(
                {'detail': 'No se puede borrar: ya forma parte de una compra.'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        return Response(status=status.HTTP_204_NO_CONTENT)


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


def compra_a_dict(compra):
    return {
        'id': compra.id,
        'comprador': compra.comprador,
        'total': compra.total,
        'fecha': compra.fecha,
        'items': [
            {
                'nombre': item.nombre,
                'cantidad': item.cantidad,
                'precio': item.precio,
            }
            for item in compra.items.all()
        ],
    }


class CompraCreateView(APIView):
    def post(self, request):
        from django.contrib.auth.models import User

        items = request.data.get('items') or []
        usuario = User.objects.filter(pk=request.data.get('usuario_id'), is_active=True).first()
        if usuario is None:
            return Response(
                {'detail': 'Tenés que iniciar sesión para comprar.'},
                status=status.HTTP_401_UNAUTHORIZED,
            )
        comprador = usuario.first_name or usuario.username
        if not items:
            return Response({'detail': 'El carrito está vacío.'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            with transaction.atomic():
                lineas = []
                total = 0
                for item in items:
                    cantidad = int(item.get('cantidad') or 0)
                    producto = Producto.objects.select_for_update().get(pk=item.get('producto'))
                    if cantidad < 1:
                        raise ValidationError({'detail': 'La cantidad tiene que ser al menos 1.'})
                    if producto.stock < cantidad:
                        raise ValidationError({
                            'detail': f'No hay stock suficiente de {producto.nombre}. Quedan {producto.stock}.',
                        })
                    total += producto.precio * cantidad
                    producto.stock -= cantidad
                    producto.save(update_fields=['stock'])
                    lineas.append((producto, cantidad, producto.precio))

                compra = Compra.objects.create(comprador=comprador, total=total, usuario=usuario)
                for producto, cantidad, precio in lineas:
                    ItemCompra.objects.create(
                        compra=compra,
                        producto=producto,
                        nombre=producto.nombre,
                        cantidad=cantidad,
                        precio=precio,
                    )
        except Producto.DoesNotExist:
            return Response({'detail': 'Un producto del carrito ya no existe.'}, status=status.HTTP_400_BAD_REQUEST)
        except (TypeError, ValueError):
            return Response({'detail': 'Los datos de la compra no son válidos.'}, status=status.HTTP_400_BAD_REQUEST)

        return Response(compra_a_dict(compra), status=status.HTTP_201_CREATED)


class CompraDetailView(APIView):
    def get(self, request, pk):
        compra = get_object_or_404(Compra.objects.prefetch_related('items'), pk=pk)
        return Response(compra_a_dict(compra))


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
