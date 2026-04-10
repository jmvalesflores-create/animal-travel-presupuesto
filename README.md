# Animal Travel — Generador de presupuestos en Excel

Aplicación web **API-first**: el usuario completa un formulario, la API valida los datos, rellena una plantilla `.xlsx` con **openpyxl** y devuelve el archivo para descarga. Sin base de datos en el MVP; generación **en memoria** (sin guardar el Excel en disco en el servidor).

**Repositorio:** [github.com/jmvalesflores-create/animal-travel-presupuesto](https://github.com/jmvalesflores-create/animal-travel-presupuesto)

---

## Qué incluye hoy (MVP)

- Un endpoint: `POST /api/v1/presupuestos/generar`
- Formulario estático en `/` (`app/static/index.html`)
- Plantilla base en `app/templates/presupuesto_base.xlsx` (si no existe, el servicio puede generar una mínima al arrancar)
- Mapeo campo → celda centralizado en `app/config/field_mapping.py`
- CORS configurable con `CORS_ORIGINS` (útil para deploy y front separado)
- Listo para desplegar en Render vía `render.yaml`

---

## Requisitos

- Python 3.11+

---

## Instalación

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Variables de entorno opcionales (local):

```bash
copy .env.example .env
```

| Variable        | Descripción                                      |
|-----------------|--------------------------------------------------|
| `CORS_ORIGINS`  | Orígenes permitidos, separados por coma, o `*`   |

---

## Ejecutar en local

```bash
uvicorn app.main:app --reload
```

- Interfaz: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- Documentación OpenAPI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- Salud: [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health)

---

## API

### `POST /api/v1/presupuestos/generar`

**Body (JSON):** `cliente`, `contacto` (opcional), `fecha`, `descripcion`, `subtotal`, `iva`, `total`.

**Respuesta:** archivo Excel (`application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`) con `Content-Disposition: attachment` y nombre único por generación.

---

## Estructura del proyecto

```text
app/
├── main.py                 # FastAPI, CORS, estáticos, /
├── api/routes_presupuestos.py
├── schemas/presupuesto.py
├── services/excel_service.py
├── config/field_mapping.py
├── templates/              # presupuesto_base.xlsx
└── static/index.html
requirements.txt
render.yaml
.env.example
```

---

## Deploy en Render (bajo costo)

### Opción A: Blueprint con `render.yaml` (recomendada)

1. Subir el proyecto a GitHub.
2. Cuenta en [Render](https://render.com/) y conectar GitHub.
3. **New +** → **Blueprint** → elegir el repositorio (Render detecta `render.yaml`).
4. Confirmar el deploy.

Comandos que usa el blueprint:

- **Build:** `pip install -r requirements.txt`
- **Start:** `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

### Opción B: Web Service manual

- Runtime: Python  
- Build: `pip install -r requirements.txt`  
- Start: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`  
- Variable de ejemplo: `CORS_ORIGINS=*` (MVP)

### Verificación post-deploy

1. `https://<tu-servicio>.onrender.com/health` → `{"status":"ok"}`
2. Abrir la raíz del servicio y probar el formulario.
3. Comprobar descarga del `.xlsx`.

---

## Próximos pasos (roadmap)

Lo siguiente es la evolución natural del MVP; no está implementado aún en este repo.

### Fase 2 — Persistencia y trazabilidad

- Base de datos (**PostgreSQL** u otra) para guardar presupuestos generados.
- **Historial** consultable (listado, filtros básicos, detalle).
- **Numeración única** por presupuesto (correlativo o UUID visible en el Excel y en la API).
- (Opcional) almacenar metadatos del archivo generado sin obligar a guardar el binario en disco en el mismo flujo.

### Fase 3 — Plantillas, formatos y operación

- **Varias plantillas** (selección por tipo de cliente, moneda o producto).
- **Generación de PDF** (mismo contenido o versión resumida para envío por correo).
- **Almacenamiento de archivos** en object storage (**S3** o compatible) para adjuntos o copias archivadas.
- **Autenticación de usuarios** (API keys, JWT u OAuth según necesidad) y, si aplica, roles.

### Mejoras transversales (cuando haga falta)

- Sustituir la plantilla auto-generada por el diseño final de negocio y ajustar `field_mapping.py`.
- Endpoints de administración (p. ej. subir plantilla solo con rol admin, nunca desde el front público).
- Tests automatizados del endpoint y del servicio Excel.
- Métricas y logs estructurados en producción.

---

## Notas de producción

- No exponer la plantilla ni rutas internas sensibles al frontend público más allá de lo necesario.
- Si el front vive en otro dominio, definir `CORS_ORIGINS` con URLs concretas (lista separada por comas), no `*` en producción con credenciales.
- El flujo actual genera el Excel en memoria; encaja bien con instancias efímeras (p. ej. free tier con cold start).
