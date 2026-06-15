from django.contrib import admin
from .models import LogErrores


@admin.register(LogErrores)
class LogErroresAdmin(admin.ModelAdmin):
    list_display = ['fecha', 'nivel_severidad', 'modulo_origen', 'descripcion', 'usuario']
    list_filter = ['nivel_severidad', 'modulo_origen']
    search_fields = ['descripcion', 'modulo_origen', 'usuario']
    readonly_fields = ['fecha', 'detalles_tecnicos']
    date_hierarchy = 'fecha'
