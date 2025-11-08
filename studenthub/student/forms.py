from django import forms
from .models import Student
from .models import Asignatura

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["cedula", "nombre", "edad", "correo", "carrera", "telefono"]

    def validar_nombre(self):
        #Traer los datos enviados por el usuario
        nombre = self.cleaned_data["nombre"].strip()
        if len(nombre) == 0:
            raise forms.ValidationError("El campo está vacio")
        return nombre


class AsignaturaForm(forms.ModelForm):
    class Meta:
        model = Asignatura
        fields = ["codigo", "nombre", "creditos", "semestre", "estudiantes"]

    def validar_nombre(self):
        #Traer los datos enviados por el usuario
        nombre = self.cleaned_data["nombre"].strip()
        if len(nombre) == 0:
            raise forms.ValidationError("El campo está vacio")
        return nombre

