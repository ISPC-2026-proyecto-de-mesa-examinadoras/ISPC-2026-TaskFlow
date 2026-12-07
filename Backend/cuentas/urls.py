from django.urls import path

from .views import LoginView, RegistroView, UsuarioDetailView, UsuarioListView

urlpatterns = [
    path('usuarios/', UsuarioListView.as_view()),
    path('usuarios/<int:pk>/', UsuarioDetailView.as_view()),
    path('login/', LoginView.as_view()),
    path('registro/', RegistroView.as_view()),
]
