from django.contrib.auth.models import AbstractUser
from django.db import models


class Usuario(AbstractUser):
    """Usuario de ArtLink: extiende el usuario de Django añadiendo un rol."""

    class Rol(models.TextChoices):
        ADMINISTRADOR = "ADMIN", "Administrador"
        GESTOR = "GESTOR", "Gestor"
        ARTISTA = "ARTISTA", "Artista"
        CLIENTE = "CLIENTE", "Cliente"

    # Regla de negocio: no pueden existir dos cuentas con el mismo correo
    email = models.EmailField("correo electrónico", unique=True)

    # Rol que determina qué puede hacer el usuario en la plataforma
    rol = models.CharField(max_length=10, choices=Rol.choices, default=Rol.CLIENTE)

    def save(self, *args, **kwargs):
        # Los superusuarios siempre son Administradores
        if self.is_superuser:
            self.rol = self.Rol.ADMINISTRADOR
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.username} ({self.get_rol_display()})"