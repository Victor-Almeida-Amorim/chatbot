from django.urls import path
from . import views

urlpatterns = [
    path('receber/', views.receber, name='receber'),
    path('cancelar/', views.cancelar, name='cancelar'),
]
