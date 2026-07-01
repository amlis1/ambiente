from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),
    path('tecnicos/', views.tecnicos),
    path('crearTecnico/', views.crearTecnico),
]