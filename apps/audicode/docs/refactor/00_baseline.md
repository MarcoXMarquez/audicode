# Línea Base (Baseline) — `audicode` (Fase 0-B)

- **Fecha:** 2026-11-19
- **Tag base:** `pre-refactor` (commit `ab38dd1` en `main`)
- **Rama de trabajo:** `refactor/estructura`

---

## 1. Métricas Iniciales del Proyecto

- **Archivos trackeados en Git bajo `audicode/`:** 798
- **Código propio (excluyendo `.venv/`, `.git_backup/`, `static/lib/`, `.pytest_cache/`, `data_backup_pre_fase2/`):** 504 archivos, 307,811 líneas (12.65 MB)
  - JavaScript: 46.11% (152 archivos, 132,535 líneas)
  - Python: 43.50% (337 archivos, 131,206 líneas)
  - CSS: 9.84% (3 archivos, 42,292 líneas)
  - Shell (Bash): 0.28% (5 archivos, 986 líneas)
  - HTML: 0.22% (2 archivos, 614 líneas)
  - SQL: 0.05% (2 archivos, 128 líneas)
  - Dockerfile / PowerShell / Batch: 0.02% (3 archivos, 50 líneas)
- **Vendor minificado (`static/lib/`):** 6 archivos, ~3.25 MB.

---

## 2. Suite de Pruebas (`pytest`)

- **Comando:** `cd /home/marco/Projects/Auditoria/audicode && .venv/bin/pytest -q`
- **Resultado:** **145 passed, 2 warnings in 7.46s**
- **Efecto secundario observado (fuga de estado al repo):** Ejecutar `pytest` modificó en disco 5 archivos trackeados en Git (`audicode/data/app.db` y `audicode/data/synthetic/unsa/xlsx/*.xlsx`) debido a que `test_api_ce_load_dataset` invoca `scripts/generar_dataset_unsa.py` sobre rutas hardcodeadas y `core/consent_engine/backends.py:L19` apunta por defecto a `data/app.db`. Los 5 archivos fueron restaurados con `git checkout` antes de iniciar Fase 1.

---

## 3. Docker Build y Arranque de Aplicación

### 3.1 `docker build`
- **Comando:** `docker build -t audicode:baseline /home/marco/Projects/Auditoria/audicode`
- **Resultado:** **EXITOSO** (325.6 s).

### 3.2 Smoke Checks HTTP en Contenedor Efímero (puerto 17000 → 7000)
- **Nota de seguridad observada:** Con `AUTH_ENABLED=false` y `APP_BIND=0.0.0.0`, `core/request_guard.py` (`assert_safe_bind`) aborta el arranque intencionalmente (`RuntimeError: Refusing to start: AUTH_ENABLED=false with APP_BIND=0.0.0.0`).
- **Arranque con configuración por defecto del contenedor (`AUTH_ENABLED=true`, `APP_BIND=0.0.0.0`):**
  - Arranque Uvicorn completado + servidor MCP interno `Built-in: RAG (rag)` conectado.
  - `GET /api/version` → **HTTP 200** (`{"version":"1.0.1"}`).
  - `GET /api/ce/health` → **HTTP 401** (`{"error":"Setup required"}` — esperado con `AUTH_ENABLED=true` sin configuración inicial; la respuesta **200 OK** en modo `consent` sin auth queda cubierta por `tests/test_mcp_and_api.py::test_api_ce_health` dentro de los 145 tests).
