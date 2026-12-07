from django.urls import path

from .views import (
    CompraCreateView,
    CompraDetailView,
    LoginView,
    ProductoDetailView,
    ProductoListView,
    UsuarioDetailView,
    UsuarioListView,
)

urlpatterns = [
    path('productos/', ProductoListView.as_view()),
    path('productos/<int:pk>/', ProductoDetailView.as_view()),
    path('compras/', CompraCreateView.as_view()),
    path('compras/<int:pk>/', CompraDetailView.as_view()),
    path('usuarios/', UsuarioListView.as_view()),
    path('usuarios/<int:pk>/', UsuarioDetailView.as_view()),
    path('login/', LoginView.as_view()),
]
