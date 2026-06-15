import uuid

from django.conf import settings
from django.db import models


class Reserva(models.Model):
    """
    Modelo de reserva de cancha (RF-04, RF-05, RF-07).
    Incluye restricción UNIQUE para evitar reservas dobles (RNF-03).
    El código QR se genera como UUID único al confirmar la reserva.
    """

    class Estado(models.TextChoices):
        CONFIRMADA = 'CONFIRMADA', 'Confirmada'
        CANCELADA = 'CANCELADA', 'Cancelada'
        NO_ASISTIDA = 'NO_ASISTIDA', 'No asistida'
        COMPLETADA = 'COMPLETADA', 'Completada'

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reservas',
        verbose_name='Usuario'
    )
    cancha = models.ForeignKey(
        'canchas.Cancha',
        on_delete=models.CASCADE,
        related_name='reservas',
        verbose_name='Cancha'
    )
    fecha = models.DateField(verbose_name='Fecha de reserva')
    hora_inicio = models.TimeField(verbose_name='Hora de inicio')
    hora_fin = models.TimeField(verbose_name='Hora de fin')
    estado = models.CharField(
        max_length=20,
        choices=Estado.choices,
        default=Estado.CONFIRMADA,
        verbose_name='Estado'
    )
    codigo_qr = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False,
        verbose_name='Código QR (Token UUID)'
    )
    fecha_creacion = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Fecha de creación'
    )
    registrada_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='reservas_registradas',
        verbose_name='Registrada por (personal)',
        help_text='Si la reserva fue registrada por un recepcionista'
    )

    class Meta:
        verbose_name = 'Reserva'
        verbose_name_plural = 'Reservas'
        ordering = ['-fecha', '-hora_inicio']
        # Restricción UNIQUE para evitar reservas dobles (RNF-03)
        constraints = [
            models.UniqueConstraint(
                fields=['cancha', 'fecha', 'hora_inicio', 'hora_fin'],
                condition=models.Q(estado='CONFIRMADA'),
                name='unique_reserva_confirmada'
            )
        ]

    def __str__(self):
        return (
            f"Reserva #{self.pk} - {self.cancha.nombre} | "
            f"{self.fecha} {self.hora_inicio}-{self.hora_fin} | "
            f"{self.get_estado_display()}"
        )
