# Imagen base oficial de Python 3.12 (versión liviana)
FROM python:3.12-slim

# Evita archivos .pyc y muestra los logs de inmediato
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Carpeta de trabajo dentro del contenedor
WORKDIR /app

# Paquetes del sistema necesarios para compilar el conector de MySQL
RUN apt-get update && apt-get install -y --no-install-recommends \
        build-essential pkg-config default-libmysqlclient-dev \
    && rm -rf /var/lib/apt/lists/*

# Instala las dependencias de Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia el código del proyecto
COPY . .

# Puerto en el que corre Django
EXPOSE 8000
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]