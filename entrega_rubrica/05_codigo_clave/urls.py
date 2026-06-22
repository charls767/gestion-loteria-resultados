from django.urls import path

from . import views

app_name = "loteria"

urlpatterns = [
    path("", views.listar_numeros, name="listar"),
    path("registrar/", views.registrar_numero, name="registrar"),
    path("<int:pk>/actualizar/", views.actualizar_numero, name="actualizar"),
    path("<int:pk>/borrar/", views.borrar_numero, name="borrar"),
]
