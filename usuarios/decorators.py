from functools import wraps

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied


def rol_requerido(*roles):
    """Permite el acceso a la vista solo a usuarios con alguno de los roles indicados."""
    def decorador(vista):
        @wraps(vista)
        @login_required  # primero exige haber iniciado sesión
        def envuelta(request, *args, **kwargs):
            if request.user.rol not in roles:
                raise PermissionDenied  # muestra la página 403
            return vista(request, *args, **kwargs)
        return envuelta
    return decorador