from django.contrib import admin
from .models import Reserva


@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ['id', 'usuario', 'cancha', 'fecha', 'hora_inicio', 'hora_fin', 'estado', 'codigo_qr']
    list_filter = ['estado', 'cancha', 'fecha']
    search_fields = ['usuario__username', 'cancha__nombre', 'codigo_qr']
    readonly_fields = ['codigo_qr', 'fecha_creacion']
    date_hierarchy = 'fecha'
