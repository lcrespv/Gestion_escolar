from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm
from .models import Asignatura
from .forms import AsignaturaForm
from django.contrib import messages

# Create your views here.
def home(request):
    return redirect("student:listar")

def listar(request):
    #select* from Student
    #Listar todos los registros de estudiante
    estudiantes = Student.objects.all()

    return render(request,"students/listar.html", {"estudiantes":estudiantes})

def crear(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Creado correctamente")
        return redirect("student:listar") #Ruta URL
    #En caso que el formulario no sea valido, o la peticion sea de tipo GET
    #se muestran los campos del formulario
    return render(request, "students/crear.html", {"form":form})
    #Renderización de la plantilla

def editar(request, pk):
    #Forma 1 de llamar a un registro de estudiante
    estudiante = get_object_or_404(Student, pk=pk)

    form = StudentForm(request.POST or None, instance=estudiante)

    if form.is_valid():
        form.save()
        messages.success(request, "Actualizado correctamente")
        return redirect("student:listar")

    return render(request, "students/editar.html",
                  {"form":form, "estudiante":estudiante})

def eliminar(request, pk):
    estudiante = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        estudiante.delete()
        messages.warning(request, "Eliminado correctamente")
        return redirect("student:listar")

    return render(request, "students/eliminar.html",
                  {"estudiante":estudiante})




# Vistas para Asignatura

def listar_asignaturas(request):
    #select* from Asignatura
    #Listar todos los registros de asignatura
    asignaturas = Asignatura.objects.all().select_related('estudiante')

    return render(request,"Asignatura/listar.html", {"asignaturas":asignaturas})

def crear_asignatura(request):
    form = AsignaturaForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Creado correctamente")
        return redirect("student:listar_asignaturas") #Ruta URL
    #En caso que el formulario no sea valido, o la peticion sea de tipo GET
    #se muestran los campos del formulario
    return render(request, "Asignatura/crear.html", {"form":form})
    #Renderización de la plantilla

def editar_asignatura(request, pk):
    #Forma 1 de llamar a un registro de asignatura
    asignatura = get_object_or_404(Asignatura, pk=pk)

    form = AsignaturaForm(request.POST or None, instance=asignatura)

    if form.is_valid():
        form.save()
        messages.success(request, "Actualizado correctamente")
        return redirect("student:listar_asignaturas")

    return render(request, "Asignatura/editar.html",
                  {"form":form, "asignatura":asignatura})

def eliminar_asignatura(request, pk):
    asignatura = get_object_or_404(Asignatura, pk=pk)
    if request.method == "POST":
        asignatura.delete()
        messages.warning(request, "Eliminado correctamente")
        return redirect("student:listar_asignaturas")

    return render(request, "Asignatura/eliminar.html",
                  {"asignatura":asignatura})

