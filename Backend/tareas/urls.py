from django.urls import path

from .views import TareaDetailView, TareaListView

urlpatterns = [
    path('tareas/', TareaListView.as_view()),
    path('tareas/<int:pk>/', TareaDetailView.as_view()),
]
