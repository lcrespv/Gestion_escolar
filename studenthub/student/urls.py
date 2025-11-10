#Path, para crear rutas
from django.urls import path
from . import views
from .models import Asignatura
from .forms import AsignaturaForm

app_name = "student"

urlpatterns = [
    path("",views.home, name="home"),
    path("listar/",views.listar, name="listar"),
    path("crear/",views.crear, name="crear"),
    path("editar/<int:pk>/",views.editar, name="editar"),
    path("eliminar/<int:pk>/",views.eliminar, name="eliminar"),

    #Rutas para Asignatura
    path("asignaturas/listar/", views.listar_asignaturas, name="listar_asignaturas"),
    path("asignaturas/crear/", views.crear_asignatura, name="crear_asignatura"),
    path("asignaturas/editar/<int:pk>/", views.editar_asignatura, name="editar_asignatura"),
    path("asignaturas/eliminar/<int:pk>/", views.eliminar_asignatura, name="eliminar_asignatura"),
]
