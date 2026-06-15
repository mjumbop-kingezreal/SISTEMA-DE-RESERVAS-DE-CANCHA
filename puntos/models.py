from django.conf import settings
from django.db import models


class PuntosHistorial(models.Model):
    """
    Historial de puntos de fidelización (RF-11).
    Registra cada acumulación y canje de puntos.
    """

    class TipoMovimiento(models.TextChoices):
        ACUMULACION = 'ACUMULACION', 'Acumulación'
        CANJE = 'CANJE', 'Canje'

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='historial_puntos',
        verbose_name='Usuario'
    )
    reserva = models.ForeignKey(
        'reservas.Reserva',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='puntos',
        verbose_name='Reserva asociada'
    )
    puntos = models.IntegerField(verbose_name='Puntos')
    tipo_movimiento = models.CharField(
        max_length=20,
        choices=TipoMovimiento.choices,
        verbose_name='Tipo de movimiento'
    )
    descripcion = models.CharField(
        max_length=200,
        blank=True,
        verbose_name='Descripción'
    )
    fecha = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Fecha del movimiento'
    )

    class Meta:
        verbose_name = 'Historial de puntos'
        verbose_name_plural = 'Historial de puntos'
        ordering = ['-fecha']

    def __str__(self):
        signo = '+' if self.tipo_movimiento == self.TipoMovimiento.ACUMULACION else '-'
        return f"{self.usuario.username}: {signo}{self.puntos} pts ({self.get_tipo_movimiento_display()})"
