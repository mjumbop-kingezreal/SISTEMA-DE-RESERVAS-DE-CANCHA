from django.db import models


class Cancha(models.Model):
    """
    Modelo de cancha deportiva (RF-09).
    Representa una cancha física del polideportivo.
    """

    class TipoDeporte(models.TextChoices):
        FUTBOL = 'FUTBOL', 'Fútbol'
        BASQUET = 'BASQUET', 'Básquet'
        VOLEY = 'VOLEY', 'Vóley'
        TENIS = 'TENIS', 'Tenis'
        MULTIUSO = 'MULTIUSO', 'Multiuso'

    nombre = models.CharField(
        max_length=100,
        verbose_name='Nombre de la cancha'
    )
    tipo_deporte = models.CharField(
        max_length=20,
        choices=TipoDeporte.choices,
        verbose_name='Tipo de deporte'
    )
    ubicacion = models.CharField(
        max_length=200,
        verbose_name='Ubicación dentro del polideportivo'
    )
    estado = models.BooleanField(
        default=True,
        verbose_name='Activa'
    )
    descripcion = models.TextField(
        blank=True,
        null=True,
        verbose_name='Descripción'
    )
    imagen = models.ImageField(
        upload_to='canchas/',
        blank=True,
        null=True,
        verbose_name='Imagen de la cancha'
    )

    class Meta:
        verbose_name = 'Cancha'
        verbose_name_plural = 'Canchas'
        ordering = ['nombre']

    def __str__(self):
        return f"{self.nombre} - {self.get_tipo_deporte_display()}"


class HorarioDisponible(models.Model):
    """
    Horarios disponibles por cancha (RF-09).
    Define las franjas horarias en las que una cancha puede ser reservada.
    """

    class DiaSemana(models.IntegerChoices):
        LUNES = 0, 'Lunes'
        MARTES = 1, 'Martes'
        MIERCOLES = 2, 'Miércoles'
        JUEVES = 3, 'Jueves'
        VIERNES = 4, 'Viernes'
        SABADO = 5, 'Sábado'
        DOMINGO = 6, 'Domingo'

    cancha = models.ForeignKey(
        Cancha,
        on_delete=models.CASCADE,
        related_name='horarios',
        verbose_name='Cancha'
    )
    dia_semana = models.IntegerField(
        choices=DiaSemana.choices,
        verbose_name='Día de la semana'
    )
    hora_inicio = models.TimeField(verbose_name='Hora de inicio')
    hora_fin = models.TimeField(verbose_name='Hora de fin')

    class Meta:
        verbose_name = 'Horario disponible'
        verbose_name_plural = 'Horarios disponibles'
        ordering = ['cancha', 'dia_semana', 'hora_inicio']
        unique_together = ['cancha', 'dia_semana', 'hora_inicio', 'hora_fin']

    def __str__(self):
        return f"{self.cancha.nombre} - {self.get_dia_semana_display()} {self.hora_inicio}-{self.hora_fin}"
