from django.urls import path
from . import views

urlpatterns = [
    path('receber/', views.receber, name='receber'),
    path('enviar_mensagens/', views.enviar_mensagens, name='enviar_mensagens'),
    path('cancelar/', views.cancelar, name='cancelar'),
]
