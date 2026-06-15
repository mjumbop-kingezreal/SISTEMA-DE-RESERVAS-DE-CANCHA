from django.contrib import admin
from .models import PuntosHistorial


@admin.register(PuntosHistorial)
class PuntosHistorialAdmin(admin.ModelAdmin):
    list_display = ['usuario', 'puntos', 'tipo_movimiento', 'descripcion', 'fecha']
    list_filter = ['tipo_movimiento']
    search_fields = ['usuario__username', 'descripcion']
    readonly_fields = ['fecha']
