# Usa una imagen base ligera de Python
FROM python:3.10-slim

# Establece el directorio de trabajo
WORKDIR /app

# Copia los requisitos (están en la carpeta agent/) e instálalos
COPY agent/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia los archivos del Agente y el Modelo:

# 1. Copia el main.py de la carpeta agent/ a la raíz del contenedor /app
COPY agent/main.py .             

# 2. Copia la carpeta model/ completa a la carpeta /app/model dentro del contenedor.
# La carpeta 'model' debe existir en el mismo nivel que la carpeta 'agent'.
COPY model /app/model           

# Exponer el puerto por defecto de Uvicorn/FastAPI
EXPOSE 8000

# Comando para ejecutar la aplicación
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]