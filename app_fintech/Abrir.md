# app_fintech - Banco Rosa

Este repositorio contiene el backend Django y plantillas básicas para el frontend.

Requisitos:
- Python 3.10+ (recomendado)
- pip
- Node.js y npm (opcional, para la interfaz React en `Rosa/frontend`)

Instrucciones básicas (Windows PowerShell):

1) Crear y activar entorno virtual

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2) Instalar dependencias Python

```powershell
pip install -r requirements.txt
```

3) Migraciones y crear superusuario

```powershell
python manage.py migrate
python manage.py createsuperuser
```

4) Ejecutar servidor de desarrollo

```powershell
python manage.py runserver
```

Abrir en el navegador: http://127.0.0.1:8000/

Integrar frontend React (opcional):

Si quieres usar la interfaz en `Rosa/frontend`:

```powershell
cd ..\Rosa\frontend
npm install
npm run build
```

Después del build, copia la carpeta `dist` o `build` generada al directorio `app_fintech/static/frontend` y ajusta las rutas en las plantillas para usar esos archivos estáticos.

Comandos útiles:
- `python manage.py makemigrations` — crear migraciones
- `python manage.py migrate` — aplicar migraciones
- `python manage.py createsuperuser` — crear admin
- `pip freeze > requirements.txt` — actualizar requerimientos

Notas:
- Para producción ajusta `DEBUG=False` y configura `ALLOWED_HOSTS` y `STATIC_ROOT` apropiadamente.
