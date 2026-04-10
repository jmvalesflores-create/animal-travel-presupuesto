# Generador de presupuestos en Excel (MVP)

## Requisitos

- Python 3.11+

## Instalacion

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Variables de entorno opcionales (local):

```bash
copy .env.example .env
```

## Ejecutar

```bash
uvicorn app.main:app --reload
```

Abrir en navegador:

- http://127.0.0.1:8000/

Documentacion API:

- http://127.0.0.1:8000/docs

## Endpoint principal

- `POST /api/v1/presupuestos/generar`

Devuelve un archivo `.xlsx` generado en memoria.

## Deploy en Render (bajo costo)

### Opcion A: usando `render.yaml` (recomendada)

1. Subir el proyecto a GitHub.
2. Crear cuenta en [Render](https://render.com/) y conectar GitHub.
3. En Render, seleccionar **New +** -> **Blueprint**.
4. Elegir tu repositorio (Render detecta `render.yaml` automaticamente).
5. Confirmar deploy.

El servicio se publica con:

- Build: `pip install -r requirements.txt`
- Start: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- Plan: free (se puede cambiar luego)

### Opcion B: crear Web Service manual

Si no usas Blueprint:

- Runtime: Python
- Build Command: `pip install -r requirements.txt`
- Start Command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- Environment Variable:
  - `CORS_ORIGINS` = `*` (MVP)

### Verificacion post-deploy

1. Abrir `https://<tu-servicio>.onrender.com/health` -> debe responder `{"status":"ok"}`.
2. Abrir `https://<tu-servicio>.onrender.com/` y probar el formulario.
3. Confirmar que descarga el archivo `.xlsx`.

## Notas de produccion

- Para frontend separado por dominio, ajustar `CORS_ORIGINS` con lista separada por coma.
  - Ejemplo: `https://mi-frontend.com,https://admin.mi-frontend.com`
- No guardar archivos en disco en Render para este flujo: el proyecto ya genera el Excel en memoria.
