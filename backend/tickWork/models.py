from django.contrib.auth.models import AbstractUser
from django.db import models


class Empresa(models.Model):
    nombre = models.CharField(max_length=150)
    correo = models.EmailField(blank=True)

    def __str__(self):
        return self.nombre


class Usuario(AbstractUser):
    class Rol(models.TextChoices):
        ADMIN = "admin", "Administrador"
        RESPONSABLE = "responsable", "Responsable"
        TRABAJADOR = "trabajador", "Trabajador"

    rol = models.CharField(max_length=20, choices=Rol.choices, default=Rol.TRABAJADOR)
    empresa = models.ForeignKey(Empresa, null=True, blank=True, on_delete=models.SET_NULL)
    responsable = models.ForeignKey(
        "self", null=True, blank=True, on_delete=models.SET_NULL
    )
