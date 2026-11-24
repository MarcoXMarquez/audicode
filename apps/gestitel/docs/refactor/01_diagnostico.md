# Diagnóstico Técnico — `GESTITEL` (Fase 0)

> **Estado:** Auditoría de solo lectura completada (sin cambios en código ni en ramas).
> **Fecha:** 2026-11-19
> **Alcance del repo:** `/home/marco/Projects/Auditoria/GESTITEL`

---

## 1. Hallazgo Crítico: Topología Git y Acoplamiento

- **Forma parte del monorepo** `/home/marco/Projects/Auditoria` (`origin: https://github.com/MarcoXMarquez/AuditoriaTIF.git`, rama `main`). Tiene **83 archivos versionados en Git**.
- Está acoplado con el `docker-compose.yml` raíz (`./GESTITEL:/app` y `./GESTITEL/init-db:/docker-entrypoint-initdb.d:ro`) y los scripts de arranque del monorepo (`run_linux.sh` lanza `uvicorn server:app --port 8000`, `run_windows.*`), además de tener su propio `GESTITEL/docker-compose.yml` y `GESTITEL/Dockerfile`.
- **Artefacto compilado versionado:** `GESTITEL/dist/` (`index.html`, `index-BeDwFaFB.js`, `index-B2kuDE4d.css`) está trackeado en Git a pesar de figurar en `.dockerignore`.

---

## 2. Métricas Base Verificadas

### 2.1 Código fuente propio (excluyendo `node_modules/`, `dist/`, `static/assets/`, `reverse/`, `.bak*`, dumps JSON)

| Lenguaje | % (bytes) | % (líneas) | Archivos | Líneas | Tamaño |
|---|---:|---:|---:|---:|---:|
| **SQL** | 66.66% | 63.20% | 3 | 17,155 | 816.1 KB |
| **Python** | 25.72% | 29.11% | 11 | 7,902 | 314.9 KB |
| **JavaScript (JSX / React)** | 4.60% | 4.47% | 6 | 1,212 | 56.3 KB |
| **HTML** | 1.46% | 1.57% | 2 | 426 | 17.8 KB |
| **CSS** | 0.96% | 0.98% | 1 | 267 | 11.8 KB |
| **JavaScript** | 0.57% | 0.59% | 2 | 160 | 7.0 KB |
| **Dockerfile** | 0.03% | 0.08% | 1 | 21 | 0.4 KB |
| **TOTAL código propio** | **100.00%** | **100.00%** | **26** | **27,143** | **1.20 MB** |

- **Si se incluyen bundles compilados e ingeniería inversa (`static/assets/` + `reverse/`):** JavaScript asciende a **83.72%** (99,797 líneas, 6.62 MB).
- **TypeScript (`.ts`/`.tsx`):** 0 archivos (0.00%).
- **Desglose del Python propio (7,902L):** solo **3,304L** son código de aplicación real (`server.py` 2,339L + `db.py` 824L + `excel_io.py` 141L); **4,213L (53.3%) corresponden a 6 scripts de parcheo de un solo uso** en raíz, y 390L a `generate_unsa_seeds.py` + `tests_templates.py`.

---

## 3. Paridad del Frontend — Hallazgo Crítico (No borrar el bundle)

Comparación directa entre los 4 artefactos HTML/JS existentes:

| Artefacto | Tamaño / Líneas | Estado y Funcionalidad Verificada | Veredicto |
|---|---|---|---|
| `static/index.html` + `static/assets/{index-CGN-Qghz.js, index-B7ou5k7V.css, marked.min.js}` | `index.html` (411L), JS bundle (1.74 MB), CSS (93.8 KB), `marked` (39 KB) | **FRONTEND REAL EN PRODUCCIÓN.** Servido por `server.py:L2336`. Contiene los 11+ módulos PIMS completos, el JS parcheado por `patch_bundle.py`, el drawer embebido del asistente IA y el script `injectCrossLinks` hacia AudiCode (`:7000`). | **CONSERVAR** como artefacto documentado en `server/public/` (nunca borrar sin paridad). |
| `src/` + `index.html` (raíz) | `index.html` (15L), `App.jsx` (107L), `ConsentsModule.jsx` (550L), `NewConsentModal.jsx` (240L), `AIAssistantDrawer.jsx` (172L), `Sidebar.jsx` (134L), `mockData.js` | **SIN PARIDAD FUNCIONAL.** Prototipo parcial en React+Vite que usa `initialConsents` local (0 llamadas `fetch`/`axios` a `/api/*`), detalle con `window.alert()`, y 10 de los 11 módulos del Sidebar son enlaces inactivos que no renderizan vistas (solo muestra `ConsentsModule`). | Mover a `client/` como base futura de reconstrucción React/Vite, sin reemplazar producción. |
| `dist/` (tracked en Git) | `index-BeDwFaFB.js` (614.9 KB) | Compilado antiguo del prototipo `src/`. **0 referencias** en `server.py` ni Docker. | Sacar de Git (`.gitignore`) y eliminar del tracking. |
| `reverse/` | `index.formatted.js` (3.27 MB), `index.min.js` (1.73 MB), `index.html` (7.8 KB) | Artefacto de ingeniería inversa del bundle original. **0 referencias** en runtime. | Mover a `archive/reverse/`. |
| `static/assets/index-CGN-Qghz.js.bak` | 1.73 MB | Backup previo a `patch_bundle.py`. | Mover a `archive/backup/`. |

---

## 4. Dumps JSON, Plantillas Excel y SQL

### 4.1 Dumps JSON (diferencia crítica en uso real)

- **`production_dump.json` (563.1 KB): SÍ SE USA EN RUNTIME.** `server.py` lo carga en arranque (`L200-210`) y lee de él en `L514-539`, `L800`, `L1377` y `L1408` para poblar en memoria `evaluation_matrices_db`, `appraisal_ranges_db`, `gap_requirements_db`, `annex_a_assessments_db`, `annex_a_controls_db`, `audits_db`, `incidents_db`, `arcop_db` y el dashboard de brecha. **No debe archivarse ni borrarse.**
- `annex_a_assessments_dump.json` (184.2 KB) y `annex_a_controls_dump.json` (96.6 KB): **0 referencias** en código Python/JS → mover a `archive/dump/`.

### 4.2 Plantillas `.xlsx` y documentos `.docx`

- 4 plantillas en raíz (`asset_template.xlsx`, `consent_template.xlsx`, `document_template.xlsx`, `process_template.xlsx`): **100% idénticas por SHA-256** a `audicode/data/templates/gestitel/*.xlsx`. Mover junto al backend (`server/resource/template/`).
- `static/media/documents/` (6 archivos `.docx`: `Declaracion_de_aplicabilidad_ES.docx`, `MAN-CONSENT-UNSA-003.docx`, `POL-PIMS-UNSA-002.docx`, `POL-SGSI-UNSA-001.docx`, `PRO-ARCO-UNSA-001.docx`, `SOA-UNSA-001.docx`): servidos vía `/media/{media_path:path}` (`server.py:L2318`) y referenciados en documentos semilla. Mover con el frontend productivo (`server/public/media/`).

### 4.3 SQL (66.66% del código propio)

- `init-db/01_init_gestitel_db.sql` (8,901L, 465.8 KB): dump completo `pg_dump` de PostgreSQL 16.15 con **73 `CREATE TABLE` y 73 bloques `COPY`**. Es montado directamente por `docker-compose.yml` en `/docker-entrypoint-initdb.d:ro` al inicializar el volumen limpio de PostgreSQL.
- `init-db/legacy/01_schema.sql` (8,118L, 73 `CREATE TABLE` y 73 `COPY`) y `init-db/legacy/02_unsa_seeds.sql` (136L, 33 `INSERT INTO`) → archivo histórico ya separado en `legacy/`.
- `generate_unsa_seeds.py` (310L): script generador que importa `server` y escribe `init-db/02_unsa_seeds.sql`. Mover a `scripts/`.

---

## 5. Backend Monolítico, Rutas Duplicadas y Raíz Contaminada

- **`server.py` (2,339L, 121 decoradores de ruta):** mezcla configuración, semillas hardcoded (`seed_canonical_unsa()`), estado en memoria desde `production_dump.json`, autenticación `/business/*`, endpoints de ~15 dominios (`/api/consents/`, `/api/assets/`, `/api/processes/`, `/api/documents/`, `/api/arcop-requests/`, `/api/audits/`, `/api/incidents/`, `/api/trainings/`, `/api/risk-*`, `/api/gap-*`, `/api/annex-a-*`, `/api/evaluation-matrices/`, `/api/appraisal-ranges/`, `/api/system-catalog*`, `/api/dashboard*`), y fallback SPA.
- **BUG DETECTADO (rutas duplicadas):** `server.py` registra dos veces seguidas las mismas 3 rutas:
  - `GET /api/assets/export/` (L958 y L1070)
  - `GET /api/assets/template/` (L962 y L1074)
  - `POST /api/assets/import/` (L969 y L1081)
  Debe deduplicarse tras diff de ambos bloques en Fase 4.
- **`db.py` (824L):** mezcla pool `psycopg2`, utilidades de serialización/normalización y 6 clases repositorio (`DocumentRepo`, `ProcessRepo`, `AssetRepo`, `EvaluationMatrixRepo`, `AppraisalRangeRepo`, `ConsentRepo`).
- **Raíz contaminada:**
  - 6 scripts de parcheo one-off (0 imports en app, 2 con rutas `/home/marco/Projects/Auditoria/GESTITEL/` hardcodeadas): `patch_bundle.py` (26L), `patch_server_db.py` (232L), `patch_server_fase2a.py` (537L), `fix_route_order.py` (185L), `update_server_full.py` (1,370L), `update_server_full_mutations.py` (1,863L) → `archive/scripts/`.
  - 2 backups: `db.py.bak_pre2a`, `server.py.bak_pre2a` → `archive/backup/`.
  - 4 capturas sueltas en raíz (`original_consents.png`, `reconstructed_ai_assistant.png`, `reconstructed_consents.png`, `reconstructed_modal.png`) + 23 PNGs en `screenshots/` → `docs/images/`.
  - `tests_templates.py` (80L): prueba de integración live contra `localhost:8000`; trasladar a `server/test/`.
- **Archivos > 800 líneas (sin contar `reverse/`, `static/assets/` ni dumps):**
  - `init-db/01_init_gestitel_db.sql` (8,901L), `init-db/legacy/01_schema.sql` (8,118L), `server.py` (2,339L), `update_server_full_mutations.py` (1,863L), `update_server_full.py` (1,370L), `db.py` (824L).

---

## 6. Verificación contra Material Icon Theme (PKief `folderIcons.ts`)

- **Iconos nativos verificados:** `server` (`folder-server`), `client` (`folder-client`), `app` (`folder-app`), `routes` (`folder-routes`), `repository` (`folder-repository`), `database` (`folder-database`), `middleware` (`folder-middleware`), `core` (`folder-core`), `config` (`folder-config`), `resource` (`folder-resource`), `template` (`folder-template`), `dump` (`folder-dump`), `public` (`folder-public`), `assets` (`folder-resource`), `media` (`folder-video`), `test` (`folder-test`), `src` (`folder-src`), `components` (`folder-vue`), `features` (`folder-features`), `views` (`folder-views`), `layout` (`folder-layout`), `ui` (`folder-ui`), `utils` (`folder-utils`), `mock` (`folder-mock`), `theme` (`folder-theme`), `migrations` (`folder-migrations`), `seeders` (`folder-seeders`), `scripts` (`folder-scripts`), `archive` (`folder-archive`), `backup` (`folder-backup`), `docs` (`folder-docs`), `history` (`folder-backup`), `images` (`folder-images`).
- **Nombres sin icono en catálogo PKief:**
  - `excel/` (para `excel_io.py`): evaluar usar `export/` (sin icono tampoco, revisar) o `lib/excel` / módulo plano `core/excel_io.py` o mantener `excel/` justificado en `DECISIONES.md`.
  - `legacy/` (bajo `database/`): equivalente con icono sería `archive/` (`folder-archive`) o `backup/` (`folder-backup`).
  - `architecture/`, `guides/`, `refactor/` bajo `docs/`: mismos criterios que `audicode`.
- **Consistencia `server/` y `client/` vs `backend/` y `frontend/`:** ambos pares tienen iconos nativos en PKief (`server`/`backend` → `folder-server`, `client`/`frontend` → `folder-client`). Se propone **`server/` y `client/`** para coincidir 1:1 con la estructura recomendada por el usuario y mantener el vocabulario unificado.
