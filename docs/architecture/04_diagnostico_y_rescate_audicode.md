# INFORME TÉCNICO DE DIAGNÓSTICO, PURGA Y RESCATE DE AUDICODE
## Proyecto: Auditoría de Sistemas 2026-B (EPIS - Universidad Nacional de San Agustín de Arequipa)
### Estándares de Referencia: ISO/IEC 27701:2025 · ISO/IEC 42001:2023 · Ley N.° 29733 (Perú)
**Entregable MD-04 — Fase 2B del Plan Maestro**  
**Fecha:** Noviembre 2026  
**Entorno de Ejecución:** Servidor Linux (`x86_64`), display virtual X11 `:99`, Python 3.12 (`audicode/.venv/`)

---

## 1. Resumen Ejecutivo

El presente documento detalla la intervención quirúrgica y arquitectónica realizada sobre el repositorio `audicode/` (heredado de la plataforma multifuncional *Odysseus*), con el objetivo de convertirlo en un **Agente Autónomo de Consentimiento y Auditor PIMS de Bajo Cómputo** para la Universidad Nacional de San Agustín de Arequipa (UNSA), acoplado al ecosistema **GESTITEL**.

La intervención se rigió por la regla estricta de **cero borrado de archivos físicos (`zero-deletion`)**: ninguna funcionalidad fue eliminada del árbol de código fuente. Toda la depuración, optimización y blindaje de seguridad se implementó mediante conmutación de entorno (`AUDICODE_MODE=consent`), compuertas de enrutamiento (*feature gating*), filtrado de herramientas y depuración selectiva del DOM.

---

## 2. Los Siete (7) Defectos Críticos Diagnosticados en la Base Heredada

| ID | Defecto Diagnosticado | Impacto en Auditoría PIMS / Consentimiento | Estrategia de Rescate Aplicada |
| :--- | :--- | :--- | :--- |
| **DEF-01** | **Herencia de Bloatware de Asistente Personal:** Existencia de submódulos masivos de correo electrónico (IMAP/Gmail), calendario (CalDAV), notas, contactos, recetas de cocina de LLMs (*Cookbook* / vLLM / tmux), y galerías de imágenes. | Consumo desmedido de memoria RAM, saturación del bucle de eventos (`asyncio`), y exposición de vectores de ataque o fuga de datos ajenos a privacidad. | Desactivación por compuerta condicional (`core/mode_config.py`) en `app.py`. Los endpoints retornan `404 Not Found` limpio. |
| **DEF-02** | **Autenticación Intrusiva y Bloqueo Local:** Exigencia obligatoria de autenticación, redirecciones forzadas a `/login` y dependencia de cookies de sesión para cualquier consulta local. | Imposibilidad de interoperar fluidamente con GESTITEL (`localhost:8000`) o ejecutar scripts de verificación local y auditoría desatendida. | Configuración de `AUTH_ENABLED=false` en `audicode/.env` y `app.py`. Enlace seguro a `127.0.0.1` con derivación transparente a usuario local. |
| **DEF-03** | **Alucinación de Capacidades en Prompts:** Inyección fija de más de 80 líneas de reglas de email, cookbook y herramientas peligrosas (`bash`, `python`, `web_search`) en `_API_AGENT_RULES` y `_AGENT_PREAMBLE`. | Gasto innecesario de más de 600 tokens por turno, desvío cognitivo del LLM hacia tareas de sistema operativo y riesgo de alucinaciones ejecutivas. | Reemplazo dinámico en `src/agent_loop.py` por las directrices de consentimiento PIMS UNSA (`_CONSENT_API_RULES`, `< 200` tokens). |
| **DEF-04** | **Servidores MCP No Relacionados y Procesos Zombi:** Lanzamiento automático en background de servidores MCP pesados (`@playwright/mcp@latest` vía `npx`, `image_gen_server.py`, `email_server.py`). | Dependencia de conectividad externa a npm/npx, demora de 3 a 5 segundos en arranque, y consumo estéril de sockets y subprocesos. | Modificación en `src/builtin_mcp.py`: en modo consentimiento se conectan únicamente `rag` y el servidor especializado `consent_pims`. |
| **DEF-05** | **Dispersión de Habilidades (*Skills*):** Inyección de habilidades genéricas no aplicables al alcance de consentimiento (ej. gestión de incidentes, derechos ARCO generales, transferencia internacional de PII). | Saturación del índice Nivel 0 del agente con metadatos irrelevantes para la verificación de bases legales (art. 12-14 Ley 29733). | Filtrado en `services/memory/skills.py` mediante `ALLOWED_CONSENT_SKILLS`, aislando exclusivamente las 7 habilidades de consentimiento. |
| **DEF-06** | **Contaminación Visual del Front-End:** Interfaz web cargada de botones y barras laterales para correo, tareas, calendario, terminal y ajustes de modelos remotos. | Desorientación del auditor e inconsistencia con la imagen institucional PIMS ISO/IEC 27701. | Inyección de `static/consent/purge.css` y `purge.js` en `static/index.html` que purga selectivamente los nodos del DOM e institucionaliza la interfaz. |
| **DEF-07** | **Pollers y Tareas en Background Innecesarias:** Ejecución desatendida de reconciliación horaria (`_ensure_default_tasks`), barridos de propietarios nulos y auditorías nocturnas no configuradas. | Bloqueos de base de datos SQLite por concurrencia y generación de logs ruidosos en ejecuciones de prueba o auditoría. | Desactivación de tareas programadas y de reconciliación en `_lifespan` de `app.py` cuando `is_consent_mode()` está activo. |

---

## 3. Matriz de los 28 Routers Gated / Desactivados en `app.py`

En modo consentimiento (`AUDICODE_MODE=consent`), los siguientes enrutadores **NO son montados** en la aplicación FastAPI, garantizando que cualquier petición HTTP hacia ellos retorne un código de estado `404 Not Found`:

| N.° | Identificador de Router | Módulo Origen | Estado en Modo Consent | Endpoint Representativo (Retorna 404) |
| :---: | :--- | :--- | :---: | :--- |
| 1 | `emoji` | `routes.emoji_routes` | **DESACTIVADO** | `/api/emoji/*` |
| 2 | `admin_wipe` | `routes.admin_wipe_routes` | **DESACTIVADO** | `/api/admin/wipe/*` |
| 3 | `research` | `routes.research.research_routes` | **DESACTIVADO** | `/api/research/*` |
| 4 | `search` | `routes.search_routes` | **DESACTIVADO** | `/api/search/*` |
| 5 | `copilot` | `routes.copilot_routes` | **DESACTIVADO** | `/api/copilot/*` |
| 6 | `chatgpt_subscription`| `routes.chatgpt_subscription_routes`| **DESACTIVADO** | `/api/chatgpt-subscription/*` |
| 7 | `tts` | `routes.tts_routes` | **DESACTIVADO** | `/api/tts/*` |
| 8 | `stt` | `routes.stt_routes` | **DESACTIVADO** | `/api/stt/*` |
| 9 | `signature` | `routes.signature_routes` | **DESACTIVADO** | `/api/signature/*` |
| 10 | `gallery` | `routes.gallery.gallery_routes` | **DESACTIVADO** | `/api/gallery/*` |
| 11 | `editor_draft` | `routes.editor_draft_routes` | **DESACTIVADO** | `/api/editor-draft/*` |
| 12 | `task` | `routes.task_routes` | **DESACTIVADO** | `/api/tasks/*` |
| 13 | `assistant` | `routes.assistant_routes` | **DESACTIVADO** | `/api/assistant/*` |
| 14 | `calendar` | `routes.calendar_routes` | **DESACTIVADO** | `/api/calendar/events` |
| 15 | `shell` | `routes.shell_routes` | **DESACTIVADO** | `/api/shell/*` |
| 16 | `cookbook` | `routes.cookbook_routes` | **DESACTIVADO** | `/api/cookbook/*` |
| 17 | `workspace` | `routes.workspace_routes` | **DESACTIVADO** | `/api/workspace/*` |
| 18 | `hwfit` | `routes.hwfit_routes` | **DESACTIVADO** | `/api/hwfit/*` |
| 19 | `compare` | `routes.compare_routes` | **DESACTIVADO** | `/api/compare/*` |
| 20 | `font` | `routes.font_routes` | **DESACTIVADO** | `/api/fonts/*` |
| 21 | `webhook` | `routes.webhook_routes` | **DESACTIVADO** | `/api/webhook/*` |
| 22 | `note` | `routes.note_routes` | **DESACTIVADO** | `/api/notes/*` |
| 23 | `email` | `routes.email_routes` | **DESACTIVADO** | `/api/email/accounts` |
| 24 | `codex` | `routes.codex_routes` | **DESACTIVADO** | `/api/codex/*` |
| 25 | `claude` | `routes.claude_routes` | **DESACTIVADO** | `/api/claude/*` |
| 26 | `vault` | `routes.vault_routes` | **DESACTIVADO** | `/api/vault/*` |
| 27 | `contacts` | `routes.contacts.contacts_routes` | **DESACTIVADO** | `/api/contacts/*` |
| 28 | `companion` | `companion` | **DESACTIVADO** | `/api/companion/*` |

### Routers Habilitados y Preservados:
Permanecen activos los 18 routers indispensables para la operación del PIMS:
`auth` (estado anónimo y salud), `upload`, `session`, `memory`, `skills`, `chat`, `history`, `preset`, `diagnostics`, `cleanup`, `personal`, `embedding`, `model`, `document`, `prefs`, `backup`, `mcp`, `api_token` (y en Fase 2D el router especializado `consent_agent`).

---

## 4. Purga y Blindaje de Herramientas (*Tools*) y MCPs

### 4.1 Herramientas Disponibles para el Agente (`ALLOWED_CONSENT_TOOLS`)
Se restringió el espacio de herramientas expuestas al LLM a las siguientes categorías controladas:
1. **Gestión Documental y de Sesión:** `read_file` (acceso controlado a datos y plantillas), `create_document`, `update_document`, `edit_document`, `suggest_document`, `manage_documents`, `ask_user`, `update_plan`, `manage_session`, `list_sessions`, `manage_skills`, `manage_memory`.
2. **Herramientas MCP de Consentimiento y RAG (Fase 2C / 2D):** `consent_search`, `consent_create`, `consent_update`, `gestitel_template_generate`, `gestitel_template_import`, `process_check_consent`, `privacy_rag_query`, `rag_search`.

### 4.2 Herramientas Bloqueadas
Cualquier intento de invocación de las siguientes herramientas es interceptado y bloqueado en `src/tool_execution.py`:
- `bash`, `python`, `web_search`, `web_fetch`, `grep`, `glob`, `ls`, `manage_bg_jobs`.
- `manage_calendar`, `manage_notes`, `resolve_contact`, `manage_contact`.
- Herramientas de correo (`list_emails`, `read_email`, `send_email`, etc.).
- Herramientas de *Cookbook* (`download_model`, `serve_model`, `list_served_models`, etc.).

### 4.3 Servidores MCP Builtin
En `src/builtin_mcp.py`:
- **Desactivados:** `image_gen` (generación sintética de imágenes), `email` (servidor IMAP local), y `builtin_browser` (`@playwright/mcp@latest` por NPX).
- **Habilitados:** `rag` (búsqueda semántica en base de conocimientos) y `consent_pims` (servidor de operaciones GESTITEL y motor de reglas).

---

## 5. Pruebas de Regresión y Verificación de Cierre

### 5.1 Suite de Pruebas Unitarias
Se ejecutó la suite de regresión con `pytest` en el entorno virtual `.venv`:
```bash
.venv/bin/pytest -q tests
```
**Resultado:**
- **67 passed, 2 warnings en 2.32s (100% de éxito)**, igualando exactamente la línea base previa a la intervención.

### 5.2 Verificación de Servicio en Vivo (`localhost:7000`)
Mediante el script automatizado `test_fase2b_live.py`, se levantó la aplicación sobre `http://127.0.0.1:7000` y se validó:
1. `GET /`: Retorna código `200 OK`, HTML limpio que contiene las inyecciones de `static/consent/purge.css` y `static/consent/purge.js`, sin redirección a autenticación.
2. `GET /api/email/accounts`: Retorna código `404 Not Found` (Router purgado exitosamente).
3. `GET /api/calendar/events`: Retorna código `404 Not Found` (Router purgado exitosamente).
4. `GET /api/health`: Retorna código `200 OK` con estado `"healthy"`.

---

## 6. Procedimiento de Reversión (*Rollback Plan*)

Dada la política de cero borrado físico, cualquier operador o auditor puede restituir el comportamiento completo de *Odysseus* en segundos a través de dos mecanismos:

### Método A: Reversión por Variable de Entorno (Sin tocar Git)
En el archivo `/home/marco/Projects/Auditoria/audicode/.env`:
```env
# Cambiar la línea:
AUDICODE_MODE=consent
# Por:
AUDICODE_MODE=full
```
Al reiniciar el servicio (`uvicorn app:app`), los 28 routers y herramientas se reactivarán íntegramente.

### Método B: Reversión Total por Git
Para restaurar el árbol al estado previo exacto:
```bash
cd /home/marco/Projects/Auditoria/audicode
git checkout pre-fase2
```
Los datos fríos previos se encuentran respaldados intactos en:
`/home/marco/Projects/Auditoria/audicode/data_backup_pre_fase2/`.
