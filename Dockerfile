# Imagen base
FROM python:3.10

# Directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar archivos al contenedor
COPY . .

# Instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Ejecutar aplicación
CMD ["python", "app.py"]