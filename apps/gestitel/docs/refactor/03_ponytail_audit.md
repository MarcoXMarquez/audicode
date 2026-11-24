# Auditoría Ponytail (`/ponytail-audit`, `/ponytail-debt`, `/ponytail-gain`) — `GESTITEL`

> Ejecutada en **Fase 6** sobre la rama `refactor/estructura` (a partir de `refactor-fase-5`). Toda simplificación aplicada cuenta con verificación por compilación Python, análisis AST de imports y validación de rutas/contratos en FastAPI (`TestClient`).

---

## 1. Hallazgos `/ponytail-audit` (ordenados por prioridad)

| Severidad | Objetivo / Archivo(s) | Hallazgo real observado | Acción en Fase 6 / Estado |
| :--- | :--- | :--- | :--- |
| **Media (Resuelta)** | `server/app/routes/*_routes.py` (`15` routers), `server/app/core/excel_io.py` (`141` L), `server/app/database/connection.py` (`177` -> `176` L) | Tras dividir `main.py` (`2294` L -> `61` L) en `15` routers en Fase 5A, todos compartían un bloque común de cabecera (`COMMON_IMPORTS`) con decenas de símbolos sin uso (`openpyxl`, `FileResponse`, repositorios no usados en ese dominio, `json` en `connection.py`, `Optional` en `excel_io.py`). | **Limpiado (`2c179b7`)**: reducidas `281` líneas redundantes dejando `0` imports no usados en routers y preservando `Json` en `connection.py` (usado por `asset_repo.py`). |
| **Media (Resuelta)** | `GESTITEL/__pycache__/` y `GESTITEL/server/resources/` | Directorio `__pycache__/` huérfano en raíz (`db.cpython-312.pyc`, `excel_io.cpython-312.pyc`, `server.cpython-312.pyc` del 30-oct) y directorio vacío `server/resources/` creado con permisos `root` por bind-mount efímero de Docker en Fase 5. | **Eliminado**: borrados de disco (`git status -s` limpio); en los smoke tests Docker se omite el `-v` al ya empaquetar `COPY . /app` el contenido de `server/`. |
| **Media (Documentada en `D2` / Fase 8)** | `client/src/` (`React/Vite`) vs `server/public/` (`index-CGN-Qghz.js`) | `client/src/` es un prototipo con datos mock (`client/src/mock/mockData.js`) y `0` llamadas reales a `/api/*`, mientras que `server/public/` aloja el bundle compilado en producción. | **Conservado (`D2`)**: sin eliminar ni sustituir el bundle vivo; brecha de paridad detallada en Fase 8 (`docs/architecture/frontend_parity.md`). |
| **Baja (Observada para Fase 7)** | `server/test/tests_templates.py` y ausencia de suite automatizada + CI | `tests_templates.py` usaba import plano `from excel_io import ...` (pre-Fase 5) sin `pytest` ni `TestClient` automatizado ni workflow CI en `.github/workflows/`. | **Programado en Fase 7**: corregir `tests_templates.py`, crear `pyproject.toml`, `requirements-dev.txt`, `test_api_contract.py` y `.github/workflows/ci.yml`. |
| **Limpieza estructural verificada** | `server/app/` (`3,608` líneas totales en `30` archivos `.py`) | Ningún módulo Python en `GESTITEL/server/app/` supera ya las `500` líneas (`main.py`: `61` L, `core/state.py`: `455` L, `consents_routes.py`: `234` L, resto entre `16` y `227` L), con `137` rutas únicas (`134` de routers + `3` estáticos/media/SPA) y `0` duplicados. | **Verificado**: `py_compile` + `TestClient` en verde (`2c179b7`). |

---

## 2. Registro de Deuda Técnica (`/ponytail-debt`)

- Escaneo automatizado ejecutado sobre el repositorio:
  ```bash
  git grep -nE '(#|//|/\*) ?(shortcut|ponytail):'
  ```
- **Resultado observado:** `0` marcadores `# shortcut:` / `// ponytail:` en `GESTITEL/`.
- **Deuda arquitectónica explícitamente documentada** (ver [`DECISIONES.md`](./DECISIONES.md)):
  - `D2`: convergencia futura entre `client/src/` (mock) y `server/public/` (SPA productiva).
  - `D3` / `D4`: conservación de `database/migrations/01_init_gestitel_db.sql` (`8,901` L) para arranque Docker Compose plug-and-play y copias locales de `*.xlsx` en `server/resource/template/`.
  - `D7`: retención conservadora de artefactos históricos en `archive/` hasta confirmación final del usuario.

---

## 3. Referencia del Benchmark `/ponytail-gain`

> Referencia informativa oficial del plugin Ponytail (`ponytail-gain`). Representa el benchmark de referencia del skill sobre tareas de control y **no** métricas medidas sobre `audicode` o `GESTITEL`.

| Métrica | Valor reportado en `/ponytail-gain` |
| :--- | :--- |
| Lines of code | `47%` (`▼ 53%`) |
| Output tokens | `55%` (`▼ 45%`) |
| Cost | `74%` (`▼ 26%`) |
| Time | `59%` (`▼ 41%`) |
| Hidden checks passed | `97%` (`no-skill 96%`) |
| Tests where the logic needs one | `98%` (`no-skill 68%`) |
| Benchmark | `benchmark · 39 tasks × 5 runs · Opus 5.5` |
