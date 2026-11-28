"""
Configuración de Django para el proyecto ArtLink.

Generado por 'django-admin startproject' con Django 5.2.
Más información: https://docs.djangoproject.com/en/5.2/topics/settings/
"""

import os
from pathlib import Path

# Rutas base del proyecto: BASE_DIR / 'subcarpeta'
BASE_DIR = Path(__file__).resolve().parent.parent


# ---------------------------------------------------------------
# SEGURIDAD
# Los valores se leen del archivo .env (que NO se sube a GitHub)
# ---------------------------------------------------------------
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "clave-solo-para-desarrollo")

# DEBUG = True solo en desarrollo; en producción debe ser False
DEBUG = os.environ.get("DJANGO_DEBUG", "0") == "1"

ALLOWED_HOSTS = ["localhost", "127.0.0.1"]


# ---------------------------------------------------------------
# APLICACIONES INSTALADAS
# ---------------------------------------------------------------
INSTALLED_APPS = [
    # Aplicaciones propias de Django
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # Aplicaciones de ArtLink
    'usuarios',  # módulo de registro, inicio de sesión y roles
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # Carpeta global de plantillas HTML (la usaremos en B.8)
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'


# ---------------------------------------------------------------
# BASE DE DATOS: MySQL (servicio "db" de docker-compose)
# ---------------------------------------------------------------
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': os.environ.get("MYSQL_DATABASE"),
        'USER': os.environ.get("MYSQL_USER"),
        'PASSWORD': os.environ.get("MYSQL_PASSWORD"),
        'HOST': os.environ.get("DB_HOST", "db"),
        'PORT': os.environ.get("DB_PORT", "3306"),
        'OPTIONS': {'charset': 'utf8mb4'},
    }
}


# ---------------------------------------------------------------
# USUARIOS Y AUTENTICACIÓN
# ---------------------------------------------------------------
# Modelo de usuario propio de ArtLink (con roles)
AUTH_USER_MODEL = 'usuarios.Usuario'

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]


# ---------------------------------------------------------------
# INTERNACIONALIZACIÓN
# ---------------------------------------------------------------
LANGUAGE_CODE = 'es'

TIME_ZONE = 'America/Caracas'

USE_I18N = True

USE_TZ = True


# ---------------------------------------------------------------
# ARCHIVOS ESTÁTICOS Y MULTIMEDIA
# ---------------------------------------------------------------
STATIC_URL = 'static/'

# Imágenes que suben los artistas (obras, fotos de perfil)
MEDIA_URL = 'media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Tipo de clave primaria por defecto
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
# Redirecciones de autenticación
LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "panel"   # tras iniciar sesión, cada usuario va a su panel
LOGOUT_REDIRECT_URL = "inicio"