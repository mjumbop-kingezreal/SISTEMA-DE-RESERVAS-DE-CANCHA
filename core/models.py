from django.db import models


class LogErrores(models.Model):
    """
    Registro de errores del sistema (RNF-08).
    Almacena errores con fecha, descripción, módulo y severidad para auditoría.
    """

    class NivelSeveridad(models.TextChoices):
        INFO = 'INFO', 'Información'
        WARNING = 'WARNING', 'Advertencia'
        ERROR = 'ERROR', 'Error'
        CRITICAL = 'CRITICAL', 'Crítico'

    fecha = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Fecha del error'
    )
    descripcion = models.TextField(verbose_name='Descripción del error')
    modulo_origen = models.CharField(
        max_length=100,
        verbose_name='Módulo de origen'
    )
    nivel_severidad = models.CharField(
        max_length=20,
        choices=NivelSeveridad.choices,
        default=NivelSeveridad.ERROR,
        verbose_name='Nivel de severidad'
    )
    usuario = models.CharField(
        max_length=150,
        blank=True,
        null=True,
        verbose_name='Usuario relacionado'
    )
    detalles_tecnicos = models.TextField(
        blank=True,
        null=True,
        verbose_name='Detalles técnicos (traceback)'
    )

    class Meta:
        verbose_name = 'Log de error'
        verbose_name_plural = 'Log de errores'
        ordering = ['-fecha']

    def __str__(self):
        return f"[{self.get_nivel_severidad_display()}] {self.fecha:%Y-%m-%d %H:%M} - {self.modulo_origen}"
