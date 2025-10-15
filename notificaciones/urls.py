from django.urls import path
from . import views

urlpatterns = [
    path('enviar/<str:tipo_notificacion>/<str:tipo_canal>/', views.enviar_notificacion),
]