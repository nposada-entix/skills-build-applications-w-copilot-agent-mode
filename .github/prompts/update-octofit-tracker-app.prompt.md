modo: 'agente'
modelo: GPT-4.1

# Actualizaciones de la aplicación Django

- Todos los archivos del proyecto Django están en el directorio `octofit-tracker/backend/octofit_tracker`.

1. Actualice `settings.py` para la conexión MongoDB y CORS.
2. Actualice `models.py`, `serializers.py`, `urls.py`, `views.py`, `tests.py` y `admin.py` para admitir usuarios, equipos, actividades, clasificación y colecciones de entrenamientos.
3. Asegúrese de que `/` apunte a la API y que `api_root` esté presente en `urls.py`.
