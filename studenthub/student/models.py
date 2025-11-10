from operator import truediv

from django.db import models


# Create your models here.
class Student(models.Model):
    cedula = models.CharField(max_length=10, blank=True, null=True, unique=True)
    nombre = models.CharField(max_length=50) #charfield
    edad = models.IntegerField() #integerField
    correo = models.EmailField(max_length= 50, blank=True, null=True, unique=True)
    carrera = models.CharField(max_length=50, null=True, blank=True)
    telefono = models.CharField(max_length=10, blank=True, null=True, unique=True)
    related_name = 'asignaturas'
    creado_en = models.DateTimeField(auto_now_add=True, blank= True, null= True)#registro de la fecha
    def __str__(self):
        return self.nombre  #muestra nombre


# Create your models here. Asignatura
class Asignatura(models.Model):
    codigo = models.CharField(max_length=10, unique=True)
    nombre = models.CharField(max_length=50) #charfield
    estudiante = models.ForeignKey(Student, on_delete=models.CASCADE, null=True, blank=True, related_name='asignaturas_tomadas')
    creditos = models.IntegerField() #integerField
    semestre = models.CharField(max_length=10, blank=True, null=True)

    creado_en = models.DateTimeField(auto_now_add=True, blank= True, null= True)#registro de la fecha automatico
    def __str__(self):
        return self.nombre  #el selector muestra el nombre