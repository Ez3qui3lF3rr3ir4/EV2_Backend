from django.contrib import admin
from .models import Equipo

@admin.register(Equipo)
class EquipoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria', 'estado', 'fecha_ingreso', 'ubicacion')
    list_filter = ('categoria', 'estado', 'fecha_ingreso')
    search_fields = ('nombre', 'ubicacion')
    ordering = ('nombre',)
    date_hierarchy = 'fecha_ingreso'