from django.urls import path
from . import views

urlpatterns = [
    path('',views.main,name="main"),
    path('ejercicio1/',views.ejercicio1, name="ejercicio1"),
    path('ejercicio1/detalle/',views.ejercicio1_detalle, name="ejercicio1-detalle"),
    path('ejercicio2/',views.ejercicio2, name="ejercicio2"),
    path('ejercicio3/',views.ejercicio3, name="ejercicio3"),
    path('ejercicio4/',views.ejercicio4, name="ejercicio4"),
]
