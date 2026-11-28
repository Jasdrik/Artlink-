from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Usuario


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    """Configuración del panel de administración para los usuarios."""

    # Campo de rol al editar un usuario
    fieldsets = UserAdmin.fieldsets + (("Rol en ArtLink", {"fields": ("rol",)}),)
    # Campos adicionales al crear un usuario nuevo
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Datos de ArtLink", {"fields": ("email", "rol")}),
    )
    list_display = ("username", "email", "rol", "is_active")
    list_filter = ("rol", "is_active")
    search_fields = ("username", "email")