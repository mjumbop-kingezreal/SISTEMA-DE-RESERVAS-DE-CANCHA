from django.contrib import admin
from .models import Cancha, HorarioDisponible


class HorarioDisponibleInline(admin.TabularInline):
    """Inline para gestionar horarios dentro de la cancha."""
    model = HorarioDisponible
    extra = 1


@admin.register(Cancha)
class CanchaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'tipo_deporte', 'ubicacion', 'estado']
    list_filter = ['tipo_deporte', 'estado']
    search_fields = ['nombre', 'ubicacion']
    inlines = [HorarioDisponibleInline]


@admin.register(HorarioDisponible)
class HorarioDisponibleAdmin(admin.ModelAdmin):
    list_display = ['cancha', 'dia_semana', 'hora_inicio', 'hora_fin']
    list_filter = ['cancha', 'dia_semana']
