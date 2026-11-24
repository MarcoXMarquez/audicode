# Diagnóstico Técnico — `audicode` (Fase 0)

> **Estado:** Auditoría de solo lectura completada (sin cambios en código ni en ramas).
> **Fecha:** 2026-11-19
> **Alcance del repo:** `/home/marco/Projects/Auditoria/audicode`

---

## 1. Hallazgo Crítico: Topología Git y Monorepo

- **No es un repositorio Git independiente.** `audicode/` y `GESTITEL/` forman parte de un único monorepo Git en `/home/marco/Projects/Auditoria` (`origin: https://github.com/MarcoXMarquez/AuditoriaTIF.git`), actualmente en rama `main` (sin tags).
- Existe `audicode/.git_backup/` (respaldo histórico del proyecto base Odysseus), actualmente ignorado en el `.gitignore` raíz.
- En la raíz del monorepo (`/home/marco/Projects/Auditoria`) existen orquestadores compartidos que acoplan ambos proyectos:
  - `docker-compose.yml` (servicios `postgres`, `gestitel` y `audicode`, montando `./audicode/data:/app/data`).
  - Lanzadores de ecosistema: `run_linux.sh`, `run_windows.bat`, `run_windows.ps1`, `install_windows.bat`, `stop_windows.bat`.
- **Implicación para la ejecución:** La rama `refactor/estructura` y los tags `pre-refactor` / `refactor-fase-N` se gestionan en el monorepo (o usando prefijos/sufijos si el usuario decide desacoplar), coordinando las rutas en el `docker-compose.yml` raíz y los scripts de arranque.

---

## 2. Métricas Base Verificadas

### 2.1 Código fuente propio (excluyendo `.venv`, `.git_backup`, `static/lib/`, `.pytest_cache`, `data_backup_pre_fase2`)

| Lenguaje | % (bytes) | % (líneas) | Archivos | Líneas | Tamaño |
|---|---:|---:|---:|---:|---:|
| **JavaScript** | 46.11% | 43.06% | 152 | 132,535 | 5.83 MB |
| **Python** | 43.50% | 42.63% | 337 | 131,206 | 5.50 MB |
| **CSS** | 9.84% | 13.74% | 3 | 42,292 | 1.24 MB |
| **Shell (Bash)** | 0.28% | 0.32% | 5 | 986 | 36.0 KB |
| **HTML** | 0.22% | 0.20% | 2 | 614 | 28.2 KB |
| **SQL** | 0.05% | 0.04% | 2 | 128 | 6.5 KB |
| **Dockerfile / PS1 / BAT** | 0.02% | 0.02% | 3 | 50 | 1.7 KB |
| **TOTAL código propio** | **100.00%** | **100.00%** | **504** | **307,811** | **12.65 MB** |

- **Vendor JS minificado (`static/lib/`):** 6 librerías (`xlsx.full.min.js`, `html2pdf.bundle.min.js`, `docx.umd.min.js`, `mammoth.browser.min.js`, `highlight.min.js`, `qrcode.min.js`, ~3.25 MB).
- **TypeScript (`.ts`/`.tsx`):** 0 archivos (0.00%).
- **Suite de pruebas (dry-run en solo lectura):** `audicode/.venv/bin/pytest -q` → **145 passed, 2 warnings in 6.20s** (76 funciones `test_*` distribuidas en 9 archivos bajo `tests/`, más parametrizaciones en `test_skills_structure.py`).

---

## 3. Auditoría de Seguridad, Secretos y Datos de Runtime

| Hallazgo | Estado actual en Git / Disco | Riesgo / Acción |
|---|---|---|
| `audicode/.env` | Existe en disco (**untracked**, nunca commiteado ni en `.git_backup`) | Mantener fuera de Git; asegurar `.env.example` completo. |
| `audicode/data/.app_key` | Existe en disco (44 B, **untracked**, nunca commiteado) | Clave Fernet/simétrica local; mover fuera del repo al directorio de runtime `temp/` (o variable `ODYSSEUS_DATA_DIR`). |
| **`audicode/data/app.db`** | **VERSIONADO EN GIT** (1.77 MB, commits `83a706f` y `ab38dd1`; exceptuado en `.gitignore` con `!data/app.db`) | **CRÍTICO:** Contiene 78 consentimientos (`ce_consents`), 1,065 registros de `ce_consent_history`, 608 `ce_findings`, 16 `chat_messages`, 7 `documents`, 4 `sessions` y un registro en `model_endpoints` para **Google Gemini** con `api_key` cifrada (`enc:...`, 168 chars). Aunque `.app_key` no está en Git, debe sacarse del tracking, rotar la clave Gemini si aplica y decidir si purgar el historial Git. |
| Runtime untracked en `data/` | `consent_engine.db` (0 B), `scheduled_emails.db` (135 KB), `memory.json`, `presets.json`, `settings.json`, `logs/` (`app.log` 496 KB), `uploads/` (`uploads.json`, `uploads.json.bak`), `cache/`, `tts_cache/`, `exports/` (`test_mcp_export_consent.xlsx`), `skills/_usage.json` | Mover ruta de runtime por defecto hacia `temp/` configurable por env var y cubrir todo en `.gitignore` y `.dockerignore`. |
| `data_backup_pre_fase2/` | Directorio untracked en disco | Verificar contenido en Fase 1 y archivar o eliminar si es respaldo redundante. |
| **Bug de ruta hardcodeada** | `core/consent_engine/backends.py:L19` define `DEFAULT_DB_PATH = os.path.join(BASE_DIR, "data", "app.db")` ignorando `DATA_DIR` / `ODYSSEUS_DATA_DIR` | Unificar con `constants.APP_DB` (en Fase 3/4, preservando env var `CONSENT_SQLITE_PATH`). |

---

## 4. Verificación de Duplicados entre Capas (Quién importa a quién)

| Par hipotético | Estado real verificado | Versión viva (canónica) | Evidencia de imports / notas |
|---|---|---|---|
| `src/search/*` ↔ `services/search/*` | 7 shims de re-export (11–14L) + `__init__.py` (29L) en `src/search/` vs 9 módulos reales (~2,489L) en `services/search/` | **`services/search/*`** | `routes/search_routes.py` importa `services.search`; 6 archivos (`agent_tools/web_tools.py`, `deep_research.py`, `chat_processor.py`, `app_initializer.py`, `research_handler.py`) aún importan vía shim `src.search`. |
| `src/memory*.py` ↔ `services/memory/*` | `src/memory.py` (387L) y `src/memory_vector.py` (251L) son **reales**; `services/memory/{memory.py (10L), memory_vector.py (5L)}` son **shims con 0 importers**. El resto de `services/memory/` (`memory_extractor.py` 659L, `skills.py` 729L, `skill_format.py` 459L, `skill_extractor.py` 306L, `skill_importer.py` 284L, `service.py` 126L) son reales. `src/memory_extractor*.py` y `src/memory_graph.py` **no existen**. | **Mixto** (`src/memory*.py` + `services/memory/*`) | Unificar `memory` y `skills` bajo `features/memory/` y `features/skills/` (o `services/`) eliminando los 2 shims muertos (`services/memory/memory.py`, `memory_vector.py`). |
| `src/research_handler.py` ↔ `services/research/*` | **DIVERGENCIA REAL (no es shim):** `src/research_handler.py` tiene **991L**; `services/research/research_handler.py` tiene **485L** y `service.py` 167L. | **`src/research_handler.py`** (en runtime) | `src/research_handler.py` tiene 2 importers vivos (`app_initializer.py`, `task_scheduler.py`); `services.research` tiene **0 importers**. Requiere diff línea a línea en Fase 4 antes de consolidar o borrar. |
| `src/youtube_handler.py` ↔ `services/youtube/*` | `src/youtube_handler.py` es shim de 23L vs `services/youtube/youtube_handler.py` (302L). | **`services/youtube/`** | `app.py` y `routes/diagnostics_routes.py` usan `services.youtube`; `chat_handler.py` y `chat_processor.py` aún usan `src.youtube_handler`. |
| `src/database.py` ↔ `core/database.py` | `src/database.py` es shim de 37L vs `core/database.py` (2,405L). | **`core/database.py`** | 62 importers directos en `core.database` vs 18 legacy en `src.database`. |
| `src/constants.py` ↔ `core/constants.py` | `core/constants.py` es shim de 12L vs `src/constants.py` (129L). | **`src/constants.py`** | 63 importers directos en `src.constants` vs 13 en `core.constants`. |
| `src/exceptions.py` ↔ `core/exceptions.py` | `src/exceptions.py` es shim de 22L (0 importers) vs `core/exceptions.py` (29L, 3 importers). | **`core/exceptions.py`** | `src/exceptions.py` es código muerto (0 importers). |
| `src/chat_helpers.py` ↔ `routes/chat_helpers.py` | **NO SON DUPLICADOS.** `src/chat_helpers.py` (316L) valida URLs, IPs y uploads; `routes/chat_helpers.py` (1,230L) construye contexto de chat, tareas post-respuesta y auth. | **Ambos vivos (roles distintos)** | Renombrar/separar claramente en Fase 4/5 (ej. `utils/upload_validation.py` vs `api/routes/chat/context.py`). |
| `routes/*.py` ↔ `routes/<dominio>/` | 6 shims planos de 14–20L (`contacts_routes.py`, `gallery_routes.py`, `gallery_helpers.py`, `history_routes.py`, `memory_routes.py`, `research_routes.py`) apuntan a subcarpetas de dominio. | **`routes/<dominio>/`** | 4 de los 6 shims tienen 0 importers (`gallery_*`, `history_routes`, `memory_routes`); `contacts_routes` (2) y `research_routes` (1) se redirigen en Fase 4. |
| `skills/` ↔ `data/skills/` ↔ `data/skills/privacy/` | `skills/` (14 dirs, 92 archivos) y `data/skills/` (92 archivos base **100% idénticos por SHA-256** + `data/skills/privacy/` con 6 skills repetidos = 12 archivos + `_usage.json`). | **`skills/` en raíz** | `data/skills/` está versionado en Git como copia literal. `tests/test_mcp_and_api.py:L337` exige `data/skills/` y `tests/test_skills_structure.py:L52` lo valida si existe; ambos se ajustan al unificar. |
| `data/templates/gestitel/*.xlsx` | 4 archivos `.xlsx` | **Idénticos a `GESTITEL/*.xlsx`** | SHA-256 idéntico (`asset_template.xlsx`, `consent_template.xlsx`, `document_template.xlsx`, `process_template.xlsx`). Mover a `resource/template/gestitel/`. |
| Posible duplicado adicional detectado | `src/url_safety.py` (96L) y `src/url_security.py` (94L) | A verificar con diff en Fase 4/6 | Mismo patrón funcional en `src/`. |

---

## 5. Arquitectura de Modos (`AUDICODE_MODE`) y Frontend

- `core/mode_config.py` establece `AUDICODE_MODE=consent` por defecto: activa 19 routers (`auth`, `upload`, `session`, `memory`, `skills`, `chat`, `history`, `preset`, `diagnostics`, `cleanup`, `personal`, `embedding`, `model`, `document`, `prefs`, `backup`, `mcp`, `api_token`, `consent_agent`) y 2 servidores MCP integrados (`rag`, `consent_pims`). El resto de ~25 routers quedan dormidos salvo que `AUDICODE_MODE=full`.
- **Frontend activo vs heredado:**
  - `static/index.html` (14 líneas) **solo carga** `/static/consent/consent_app.js` (2,813L) y `/static/consent/consent_app.css` (2,494L).
  - `static/app.js` (4,208L), `static/style.css` (39,761L, 287 secciones CSS) y `static/js/` (79 archivos sueltos + 9 subcarpetas, incl. `editor/` con 53 archivos) pertenecen al **Workbench Odysseus completo**, referenciados aún por `static/sw.js` (49 rutas `/static/...`) y `static/login.html` (`/static/style.css`).
- **Infraestructura mezclada con dominio en `core/`:** `core/consent_engine/` (14 módulos de dominio PIMS) convive con infraestructura (`database.py`, `auth.py`, `middleware.py`, `request_guard.py`, `session_manager.py`). Deben separarse en `features/consent_engine/`, `database/` y `api/middleware/`.

---

## 6. Raíz Contaminada, Scripts, Capturas y Herencia "Odysseus"

1. **Raíz contaminada:**
   - `temp_sge.js` (tracked, 7.6 KB, fragmento minificado React de GESTITEL, 0 refs) → borrar o mover a `archive/`.
   - `yge_dump.js` (tracked, 9.1 KB, fragmento minificado React de GESTITEL, 0 refs) → borrar o mover a `archive/`.
   - `NOTAS_FASE0.md` (tracked, 93L) → mover a `docs/history/fase0/`.
   - `baseline_pytest.txt` (untracked) → borrar (la línea base oficial irá en `docs/refactor/00_baseline.md`).
   - `test_fase2b_live.py` (untracked, rutas absolutas `/home/marco/...`) → mover a `archive/scripts/` o borrar tras confirmación.
   - `static/index.html.odysseus.bak` (untracked, 288 KB, 3,680L; no existe en raíz) → mover a `archive/` o borrar.
2. **Scripts mezclados (`scripts/`):**
   - 21 CLIs `odysseus` / `odysseus-*` + `_lib/cli.py` + `_completion/odysseus.{bash,zsh}` → `scripts/cli/`.
   - Utilidades operativas (`add_hwfit_models.py`, `check-docker-gpu.sh`, `check-docker-amd-gpu.sh`, `diffusion_server.py`, `hf_download.py`, `import_from_vllm_recipes.py`, `index_documents.py`, `migrate_faiss_to_chroma.py`, `update_database.py`, `pr_blocker_audit.py`, `demo_email/`, etc.) → `scripts/dev/`.
   - Dataset y evaluación (`generar_dataset_unsa.py`, `validar_dataset.py`, `medir_fase2.py`) → `scripts/seeders/`.
   - Scripts one-off históricos (`fix_paths.py` 9L, `completar_skills_structure.py` 193L, `crear_skills_fase2d.py` 230L, `agent_migration_manifest.py`, `claim_ownerless.py`, `backfill_model_release_dates.py`) → evaluar en Fase 1/4 y mover los one-off sin uso a `archive/scripts/`.
   - Build Windows (`build_windows.ps1`, `audicode.spec`, `audicode_desktop.py`, `launcher.py`, `AudiCode_Desktop.bat`) → consolidar en `desktop/` (icono nativo PKief).
3. **Herencia `odysseus`:** **1,541 ocurrencias en 170 archivos**, incluyendo headers HTTP (`X-Odysseus-Internal-Token`, `X-Odysseus-Owner`), variables de entorno (`ODYSSEUS_DATA_DIR`, `ODYSSEUS_INPROCESS_TASKS`, `ODYSSEUS_MODEL_KEEPALIVE`), Service Worker (`odysseus-v336`), 21 scripts CLI e `integrations/{claude,codex}/skills/odysseus`. **Decisión pendiente de aprobación** antes de renombrar contratos externos.
4. **Capturas dispersas:** `screenshots/` (19 PNGs, incl. `before/` y `after/`), `assets/screenshot.png` y `docs/fase2/capturas/` (9 PNGs) → consolidar en `docs/images/`.

---

## 7. Archivos > 800 Líneas (75 archivos totales)

- **CSS / JS Frontend (top críticos):**
  - `static/style.css` (**39,761L**), `static/js/document.js` (**10,633L**), `static/js/emailLibrary.js` (**7,531L**), `static/js/slashCommands.js` (**6,513L**), `static/js/settings.js` (**5,782L**), `static/js/notes.js` (**5,372L**), `static/js/chat.js` (**5,208L**), `static/app.js` (**4,208L**), `static/js/cookbookRunning.js` (**4,123L**), `static/js/cookbookServe.js` (**3,917L**), `static/js/galleryEditor.js` (**3,798L**), `static/js/calendar.js` (**3,722L**), `static/js/sessions.js` (**3,492L**), `static/js/documentLibrary.js` (**3,420L**), `static/js/cookbook.js` (**3,273L**), `static/js/admin.js` (**3,115L**), `static/js/tasks.js` (**2,949L**), `static/js/gallery.js` (**2,889L**), **`static/consent/consent_app.js` (2,813L)**, `static/js/chatRenderer.js` (2,710L), `static/js/cookbook-hwfit.js` (2,572L), **`static/consent/consent_app.css` (2,494L)**, `static/js/theme.js` (2,115L), `static/js/skills.js` (1,970L), más otros 11 archivos JS entre 802L y 1,560L.
- **Python Backend (top críticos):**
  - `routes/email_routes.py` (**4,943L**), `src/agent_loop.py` (**4,067L**), `routes/cookbook_routes.py` (**3,825L**), `src/builtin_actions.py` (**2,776L**), `src/task_scheduler.py` (**2,604L**), `src/llm_core.py` (**2,561L**), `mcp_servers/email_server.py` (**2,557L**), `routes/model_routes.py` (**2,507L**), `core/database.py` (**2,405L**), `routes/gallery/gallery_routes.py` (**1,966L**), `src/visual_report.py` (**1,933L**), `routes/email_helpers.py` (**1,875L**), `routes/document_routes.py` (**1,738L**), `routes/shell_routes.py` (**1,690L**), `routes/skills_routes.py` (**1,664L**), `routes/chat_routes.py` (**1,649L**), `routes/calendar_routes.py` (**1,636L**), `src/tools/cookbook.py` (1,519L), `src/tool_schemas.py` (1,493L), `routes/cookbook_helpers.py` (1,377L), `routes/session_routes.py` (1,298L), `app.py` (1,275L), `routes/chat_helpers.py` (1,230L), `routes/email_pollers.py` (1,206L), `src/tool_parsing.py` (1,194L), `routes/task_routes.py` (1,181L), `scripts/diffusion_server.py` (1,170L), `src/ai_interaction.py` (1,136L), `scripts/pr_blocker_audit.py` (1,051L), `src/tool_execution.py` (1,050L), `src/research_handler.py` (991L), `src/deep_research.py` (929L), `routes/note_routes.py` (915L), `routes/codex_routes.py` (910L), `services/hwfit/hardware.py` (907L), `routes/contacts/contacts_routes.py` (900L), `core/consent_engine/backends.py` (883L), `routes/auth_routes.py` (838L).

---

## 8. Verificación contra Material Icon Theme (PKief `folderIcons.ts`)

Consultado directamente el catálogo oficial (`954` mapeos de carpetas):
- **Carpetas con icono nativo:** `src` (`folder-src`), `app` (`folder-app`), `api` (`folder-api`), `core` (`folder-core`), `database` (`folder-database`), `features` (`folder-features`), `agent` (`folder-robot`), `integrations` (`folder-connection`), `claude` (`folder-claude`), `utils` (`folder-utils`), `routes` (`folder-routes`), `middleware` (`folder-middleware`), `guard` (`folder-guard`), `web` (`folder-public`), `js` (`folder-javascript`), `css` (`folder-css`), `ui` (`folder-ui`), `lib` (`folder-lib`), `theme` (`folder-theme`), `layout` (`folder-layout`), `font` (`folder-font`), `images` (`folder-images`), `favicon` (`folder-favicon`), `skills` (`folder-skills`), `resource` (`folder-resource`), `template` (`folder-template`), `seeders` (`folder-seeders`), `config` (`folder-config`), `scripts` (`folder-scripts`), `cli` (`folder-command`), `dev` (`folder-development`), `test` (`folder-test`), `e2e` (`folder-coverage`), `benchmark` (`folder-benchmark`), `docs` (`folder-docs`), `history` (`folder-backup`), `docker` (`folder-docker`), `desktop` (`folder-desktop`), `archive` (`folder-archive`), `temp` (`folder-temp`), `servers` (`folder-server`).
- **Carpetas propuestas sin icono propio (requieren aprobación en `DECISIONES.md`):**
  - `mcp` (Paquete Python de dominio; no tiene equivalente más claro en PKief; su subcarpeta `servers` sí tiene `folder-server`).
  - `consent_engine` (Nombre específico del dominio PIMS; alternativa: `consent` tampoco tiene icono, o `privacy` tampoco).
  - `companion` / `codex` (Nombres propios de integraciones bajo `integrations/`).
  - `architecture`, `guides`, `refactor` (Subcarpetas semánticas bajo `docs/`).
  - **Cambio recomendado respecto al borrador inicial:** usar `desktop/` (`folder-desktop`) en lugar de `packaging/desktop/`, `scripts/seeders/` (`folder-seeders`) en lugar de `scripts/dataset/`, y `temp/` (`folder-temp`) en lugar de `var/`.
