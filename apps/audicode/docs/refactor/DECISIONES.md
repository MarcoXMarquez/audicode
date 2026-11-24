# Registro de Decisiones de Reestructuración — `audicode`

> Decisiones aprobadas para la ejecución conservadora de la reestructuración en `audicode/`.

---

## D1. Topología Git (Monorepo)
- **Contexto:** `audicode/` y `GESTITEL/` conviven en `/home/marco/Projects/Auditoria` (remoto `AuditoriaTIF.git`), compartiendo `docker-compose.yml` y lanzadores raíz (`run_linux.sh`, `run_windows.*`).
- **Decisión:** Usar una única rama `refactor/estructura` en el monorepo desde el tag `pre-refactor`, etiquetando cierres por fase (`refactor-fase-N`).

## D2. Retiro de `data/app.db` de Git y Rotación de Clave Gemini
- **Contexto:** `audicode/data/app.db` (1.77 MB) estaba versionado explícitamente (`!data/app.db` en `.gitignore`) y contiene un registro en `model_endpoints` para Google Gemini con `api_key` cifrada (`enc:...`), además de datos de prueba PIMS modificados automáticamente al ejecutar `pytest`. `.env` y `data/.app_key` nunca fueron commiteados.
- **Decisión:** Retirar `data/app.db` del índice Git (`git rm --cached`) en Fase 1 y trasladar los datos de runtime por defecto a `temp/` (configurable vía `AUDICODE_DATA_DIR` / `ODYSSEUS_DATA_DIR`). **Alerta de seguridad abierta para el usuario:** rotar la API key de Google Gemini almacenada en la base histórica y decidir al final si se purga `data/app.db` del historial Git con `git filter-repo`.

## D3. Frontend Workbench Odysseus Heredado (`static/app.js`, `static/style.css`, `static/js/`)
- **Contexto:** Con `AUDICODE_MODE=consent` por defecto, `static/index.html` carga únicamente `static/consent/consent_app.js` y `consent_app.css`. Sin embargo, `core/mode_config.py`, `static/login.html` y `static/sw.js` preservan soporte para modo `full`.
- **Decisión:** Conservar y modularizar el frontend completo del Workbench bajo `web/` (en lugar de archivarlo) para no romper `AUDICODE_MODE=full`, aislando `web/lib/` como vendor y dividiendo `style.css` y `consent_app.*` por capas y features en Fase 5.

## D4. Herencia del Nombre `"odysseus"`
- **Contexto:** Se detectaron 1,541 ocurrencias de `odysseus` en 170 archivos, incluyendo variables de entorno (`ODYSSEUS_DATA_DIR`, `ODYSSEUS_INPROCESS_TASKS`, `ODYSSEUS_MODEL_KEEPALIVE`), headers HTTP (`X-Odysseus-Internal-Token`, `X-Odysseus-Owner`), 21 scripts CLI e integraciones Claude/Codex.
- **Decisión:** Adoptar estrategia conservadora: añadir alias `AUDICODE_DATA_DIR` manteniendo compatibilidad 100% con `ODYSSEUS_DATA_DIR` y headers existentes; mantener los CLI en `scripts/cli/` y las integraciones sin ruptura silenciosa hasta aprobación explícita de renombrado total en la lista de decisiones finales.

## D5. Carpetas sin Icono Nativo en Material Icon Theme (PKief)
- **Contexto:** Verificados los 954 mapeos de `folderIcons.ts`. Algunas carpetas de dominio o documentación (`mcp`, `consent_engine`, `companion`, `codex`, `architecture`, `guides`, `refactor`) no tienen icono propio en el catálogo.
- **Decisión:** Se priorizaron equivalentes con icono nativo cuando aplica (`desktop/` en lugar de `packaging/desktop/`, `scripts/seeders/` en lugar de `scripts/dataset/`, `temp/` en lugar de `var/`, `test/` en lugar de `tests/`). Las excepciones mencionadas (`mcp`, `consent_engine`, `companion`, `codex`, `architecture`, `guides`, `refactor`) se conservan por claridad semántica y quedan documentadas en `docs/architecture/convenciones.md`.

## D6. Respaldo Local `data_backup_pre_fase2/`
- **Contexto:** Existe la carpeta local no trackeada `audicode/data_backup_pre_fase2/`.
- **Decisión:** Se mantiene ignorada en `.gitignore` y `.dockerignore` sin borrarla automáticamente del disco del usuario; se reportará al cierre para confirmación de eliminación manual.

## D7. Reconciliación de `research_handler` (Fase 4.7)
- **Contexto:** Coexistían `research_handler_live.py` (991 líneas, ex `src/research_handler.py`) y `research_handler_legacy.py` (485 líneas, ex `services/research/research_handler.py`). El diff línea a línea (911 líneas de diff unificado) confirmó que `live` es la implementación activa en producción (`app_initializer.py` y `task_scheduler.py`) e incorpora `synthesize_query`, `_bounded_int`, `_format_probe_failure`, sanitización de `session_id` con `_research_json_path` (guardia contra path-traversal) y `_format_research_report` delegado al frontend; `legacy` carecía de esas mejoras y solo era importada por `features/research/__init__.py` y `service.py` (sin llamadores activos de `ResearchService`).
- **Decisión:** Consolidar `research_handler_live.py` como `features/research/research_handler.py` (`git mv`), eliminar `research_handler_legacy.py` (`git rm`) y conservar la fachada `features/research/service.py` redirigida al handler canónico para mantener íntegro `import audicode.features`.

## D8. Alcance de Modularización en Fase 5 (`audicode` Core/PIMS vs Workbench Heredado)
- **Contexto:** Tras completar la división modular de la capa de base de datos (`database/` -> `engine.py`, `orm_models.py`, `migrations.py`, `queries.py` + fachada `database.py`), del arranque FastAPI (`core/lifecycle.py` + `api/middleware/app_middlewares.py` extraídos de `app.py`), del motor de consentimientos (`features/consent_engine/backends/`), y del frontend PIMS activo (`web/css/features/consent/` en 7 parciales y `web/js/features/consent/` en ES modules por dominio/vista), aún permanecen monolitos heredados del workbench Odysseus (`agent_loop.py`, `email_routes.py`, `cookbook_routes.py`, `builtin_actions.py`, `task_scheduler.py` y `web/css/base/style.css`).
- **Decisión:** Conservar sin dividir los monolitos heredados del workbench Odysseus durante la Fase 5, priorizando la regla de movimiento seguro sin cobertura unitaria dedicada para esas rutas legadas. Quedan inventariados como deuda técnica documentada para futuras iteraciones con tests de regresión específicos.

## D9. Conservación de `url_safety.py` y `url_security.py` (Fase 6)
- **Contexto:** El diagnóstico inicial señaló posible duplicación entre `audicode/src/audicode/utils/url_safety.py` (96 líneas) y `audicode/src/audicode/utils/url_security.py` (94 líneas). El rastreo completo de referencias en Fase 6 verificó que ambos módulos tienen consumidores activos distintos y lógica de seguridad SSRF especializada: `url_safety.check_outbound_url` cuenta con 11 sitios de llamada en 7 módulos (`agent/ai_interaction.py`, `routes/contacts/`, `embedding_routes.py`, `gallery/`, `note_routes.py`, `skills/skill_importer.py`, `integrations/integrations.py`), mientras que `url_security.validate_public_http_url` es importado por `routes/webhook_routes.py`.
- **Decisión:** Conservar ambos módulos intactos en `audicode/src/audicode/utils/` sin fusionar ni modificar reglas de validación o protección SSRF, cumpliendo la regla innegociable de no alterar lógica de seguridad.
