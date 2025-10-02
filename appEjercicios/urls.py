from django.urls import path
from . import views

urlpatterns = [
    path('ejercicio1/',views.ejercicio1),
    path('ejercicio2/',views.ejercicio2),
    path('ejercicio3/',views.ejercicio3),
    path('ejercicio4/',views.ejercicio4),
]
