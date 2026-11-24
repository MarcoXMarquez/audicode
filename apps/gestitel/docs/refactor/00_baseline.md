# Línea Base (Baseline) — `GESTITEL` (Fase 0-B)

- **Fecha:** 2026-11-19
- **Tag base:** `pre-refactor` (commit `ab38dd1` en `main`)
- **Rama de trabajo:** `refactor/estructura`

---

## 1. Métricas Iniciales del Proyecto

- **Archivos trackeados en Git bajo `GESTITEL/`:** 83
- **Código propio (excluyendo `node_modules/`, `dist/`, `static/assets/`, `reverse/`, `.bak*`, dumps JSON):** 26 archivos, 27,143 líneas (1.20 MB)
  - SQL: 66.66% (3 archivos, 17,155 líneas)
  - Python: 25.72% (11 archivos, 7,902 líneas — de los cuales 4,213 líneas corresponden a 6 scripts de parcheo one-off)
  - JavaScript (JSX / React): 4.60% (6 archivos, 1,212 líneas)
  - HTML: 1.46% (2 archivos, 426 líneas)
  - CSS: 0.96% (1 archivo, 267 líneas)
  - JavaScript: 0.57% (2 archivos, 160 líneas)
  - Dockerfile: 0.03% (1 archivo, 21 líneas)
- **Incluyendo bundles compilados e ingeniería inversa (`static/assets/` + `reverse/`):** JavaScript = 83.72% (99,797 líneas, 6.62 MB).

---

## 2. Suite de Pruebas Unitarias / Integración

- **Estado inicial:** No existe una suite `pytest` unitaria automatizada en `GESTITEL/`.
- Solo existe [tests_templates.py](file:///home/marco/Projects/Auditoria/GESTITEL/tests_templates.py) (80 líneas), prueba manual de integración HTTP contra `http://localhost:8000` (se integrará como suite `pytest` con `TestClient` en Fase 7).

---

## 3. Docker Build y Arranque de Aplicación

### 3.1 `docker build`
- **Comando:** `docker build -t gestitel:baseline /home/marco/Projects/Auditoria/GESTITEL`
- **Resultado:** **EXITOSO** (39.7 s).

### 3.2 Smoke Checks HTTP en Contenedor Efímero (puerto 18000 → 8000)
- Contenedor arrancó en modo resiliente en memoria al no haber PostgreSQL conectado en el smoke test aislado (`Uvicorn running on http://0.0.0.0:8000`).
- `GET /` → **200 OK** (HTML productivo sirviendo `index-CGN-Qghz.js`).
- `GET /api/consents/` → **200 OK** (`{"count":0,"next":null,"previous":null,"results":[]}`).
- `GET /api/assets/template/` → **200 OK** (archivo `.xlsx` válido con hoja `'Plantilla'` verificada vía `openpyxl`).
