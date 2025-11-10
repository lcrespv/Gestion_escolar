from django import forms
from .models import Student
from .models import Asignatura

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["cedula", "nombre", "edad", "correo", "carrera", "telefono"]

    def clean_nombre(self):
        """Validar que el nombre no esté vacío"""
        nombre = self.cleaned_data.get("nombre", "").strip()
        if not nombre:
            raise forms.ValidationError("El nombre no puede estar vacío.")
        return nombre


class AsignaturaForm(forms.ModelForm):
    class Meta:
        model = Asignatura
        fields = ["codigo", "nombre", "estudiante", "creditos", "semestre"]

    def clean_nombre(self):
        """Validar que el nombre no esté vacío"""
        nombre = self.cleaned_data.get("nombre", "").strip()
        if not nombre:
            raise forms.ValidationError("El nombre de la asignatura no puede estar vacío.")
        return nombre
    
    def clean_creditos(self):
        """Validar que los créditos sean mayores que 0"""
        creditos = self.cleaned_data.get("creditos")
        if creditos is not None and creditos <= 0:
            raise forms.ValidationError("Los créditos deben ser un número mayor que cero (positivo).")
        return creditos

