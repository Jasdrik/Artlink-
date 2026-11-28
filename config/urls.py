from django.contrib import admin
from django.urls import include, path

from usuarios import views as usuarios_views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", usuarios_views.inicio, name="inicio"),     # página principal
    path("usuarios/", include("usuarios.urls")),        # registro, login, logout, paneles
]