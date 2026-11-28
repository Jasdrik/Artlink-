from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .decorators import rol_requerido
from .forms import RegistroForm
from .models import Usuario


def inicio(request):
    """Página principal: la ven visitantes y usuarios registrados."""
    return render(request, "inicio.html")


def registro(request):
    """Registra un usuario nuevo y le inicia sesión automáticamente."""
    if request.user.is_authenticated:
        return redirect("panel")

    if request.method == "POST":
        form = RegistroForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)  # inicia sesión tras registrarse
            return redirect("panel")
    else:
        form = RegistroForm()

    return render(request, "usuarios/registro.html", {"form": form})


@login_required
def panel(request):
    """Envía a cada usuario al panel que corresponde a su rol."""
    destinos = {
        Usuario.Rol.ADMINISTRADOR: "panel_admin",
        Usuario.Rol.GESTOR: "panel_gestor",
        Usuario.Rol.ARTISTA: "panel_artista",
        Usuario.Rol.CLIENTE: "panel_cliente",
    }
    return redirect(destinos[request.user.rol])


@rol_requerido(Usuario.Rol.ADMINISTRADOR)
def panel_admin(request):
    return render(request, "paneles/admin.html")


@rol_requerido(Usuario.Rol.GESTOR, Usuario.Rol.ADMINISTRADOR)
def panel_gestor(request):
    return render(request, "paneles/gestor.html")


@rol_requerido(Usuario.Rol.ARTISTA)
def panel_artista(request):
    return render(request, "paneles/artista.html")


@rol_requerido(Usuario.Rol.CLIENTE)
def panel_cliente(request):
    return render(request, "paneles/cliente.html")