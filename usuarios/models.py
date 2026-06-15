from django.contrib.auth.models import AbstractUser
from django.db import models


class Usuario(AbstractUser):
    """
    Modelo de usuario personalizado que extiende AbstractUser.
    Incluye campos adicionales: teléfono, rol y puntos acumulados.
    Roles: USUARIO, PERSONAL, ADMINISTRADOR (RF-02, RNF-02).
    Contraseñas cifradas con PBKDF2 por defecto en Django (RNF-01).
    """

    class Rol(models.TextChoices):
        USUARIO = 'USUARIO', 'Usuario'
        PERSONAL = 'PERSONAL', 'Personal Recepcionista'
        ADMINISTRADOR = 'ADMINISTRADOR', 'Administrador'

    telefono = models.CharField(
        max_length=15,
        blank=True,
        null=True,
        verbose_name='Teléfono'
    )
    rol = models.CharField(
        max_length=20,
        choices=Rol.choices,
        default=Rol.USUARIO,
        verbose_name='Rol'
    )
    puntos_acumulados = models.PositiveIntegerField(
        default=0,
        verbose_name='Puntos acumulados'
    )

    class Meta:
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'
        ordering = ['username']

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_rol_display()})"

    @property
    def es_administrador(self):
        return self.rol == self.Rol.ADMINISTRADOR or self.is_superuser

    @property
    def es_personal(self):
        return self.rol == self.Rol.PERSONAL

    @property
    def es_usuario(self):
        return self.rol == self.Rol.USUARIO
