from django.db import models


# Create your models here.
class Student(models.Model):
    cedula = models.CharField(max_length=10, blank=True, null=True, unique=True)
    nombre = models.CharField(max_length=50) #charfield
    edad = models.IntegerField() #integerField
    correo = models.EmailField(max_length= 50, blank=True, unique=True)
    carrera = models.CharField(max_length=50)
    telefono = models.CharField(max_length=10, blank=True, null=True, unique=True)

    creado_en = models.DateTimeField(auto_now_add=True, blank= True, null= True)
    #Registro de la fecha automático



# Create your models here. Asignatura
class Asignatura(models.Model):
    codigo = models.CharField(max_length=10, blank=True, null=True, unique=True)
    nombre = models.CharField(max_length=50) #charfield
    estudiantes = models.ManyToManyField(Student, related_name='asignaturas')
    creditos = models.IntegerField() #integerField
    semestre = models.CharField(max_length=10)

    creado_en = models.DateTimeField(auto_now_add=True, blank= True, null= True)
    #Registro de la fecha automático

    