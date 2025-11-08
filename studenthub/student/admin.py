from django.contrib import admin
from .models import Student

# Register your models here.
class StudentAdmin(admin.ModelAdmin):
    list_display = ("cedula","nombre","correo", "carrera",)
    search_fields = ("cedula", "nombre", "correo",)
admin.site.register(Student, StudentAdmin)

