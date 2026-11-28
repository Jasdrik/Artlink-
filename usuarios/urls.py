from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path("registro/", views.registro, name="registro"),
    path("login/", auth_views.LoginView.as_view(template_name="usuarios/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    # Paneles según el rol del usuario
    path("panel/", views.panel, name="panel"),
    path("panel/administrador/", views.panel_admin, name="panel_admin"),
    path("panel/gestor/", views.panel_gestor, name="panel_gestor"),
    path("panel/artista/", views.panel_artista, name="panel_artista"),
    path("panel/cliente/", views.panel_cliente, name="panel_cliente"),
]