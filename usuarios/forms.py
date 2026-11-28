from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Usuario


class RegistroForm(UserCreationForm):
    """Formulario público de registro: solo permite ser Artista o Cliente."""

    # Los roles Administrador y Gestor NO se ofrecen aquí: los asigna el admin
    rol = forms.ChoiceField(
        choices=[("ARTISTA", "Artista"), ("CLIENTE", "Cliente")],
        label="Quiero registrarme como",
    )

    class Meta(UserCreationForm.Meta):
        model = Usuario
        fields = ("username", "email", "rol")
        