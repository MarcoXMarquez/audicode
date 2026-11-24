# Auditoría Ponytail (`/ponytail-audit`, `/ponytail-debt`, `/ponytail-gain`) — `audicode`

> Ejecutada en **Fase 6** sobre la rama `refactor/estructura` (a partir de `refactor-fase-5`). Toda limpieza aplicada cuenta con verificación por AST, grep de referencias y ejecución completa de `pytest` + `import audicode.app` (`AUTH_ENABLED=true`), preservando intacta toda lógica de seguridad, validación y consentimiento/PII.

---

## 1. Hallazgos `/ponytail-audit` (ordenados por prioridad)

| Severidad | Objetivo / Archivo(s) | Hallazgo real observado | Acción en Fase 6 / Estado |
| :--- | :--- | :--- | :--- |
| **Alta (Diferida con evidencia)** | Monolitos heredados del workbench Odysseus:<br>- `src/audicode/api/routes/email_routes.py` (`4943` L)<br>- `src/audicode/agent/agent_loop.py` (`4067` L)<br>- `src/audicode/api/routes/cookbook_routes.py` (`3825` L)<br>- `src/audicode/agent/builtin_actions.py` (`2776` L)<br>- `src/audicode/agent/task_scheduler.py` (`2604` L) | Superan ampliamente el umbral de `800` líneas, pero corresponden a capacidades heredadas del workbench Odysseus sin cobertura unitaria dedicada en `tests/` (`D8`). | **Diferido (`D8`)**: conservado sin dividir en Fases 5–6 para evitar regresiones sin tests de regresión específicos. |
| **Media (Resuelta)** | `web/js/features/consent/purge.js` (`17` L) | Script IIFE legado para ocultar paneles no-PIMS vía DOM. El `git grep` mostró `0` referencias en runtime (`web/index.html`, JS o Python), superado por `consent_app.js` y `web/css/features/consent/`. | **Archivado**: movido con `git mv` a `archive/web/purge.js` y registrado en `archive/README.md` (`aecb56f`). |
| **Media (Conservada por seguridad)** | `src/audicode/utils/url_safety.py` (`96` L) y `src/audicode/utils/url_security.py` (`94` L) | Ambos validan URLs salientes contra SSRF, pero atienden contratos distintos: `url_safety.check_outbound_url` tiene `11` invocaciones en `7` módulos (`ai_interaction.py`, `contacts_routes.py`, `embedding_routes.py`, `gallery_routes.py`, `note_routes.py`, `skill_importer.py`, `integrations.py`) y `url_security.validate_public_http_url` es usado por `webhook_routes.py`. | **Conservado (`D9`)**: prohibido alterar lógica de seguridad/validación (`DECISIONES.md#D9`). |
| **Baja (Resuelta)** | `src/audicode/database/queries.py` (`185` -> `184` L) y `src/audicode/features/consent_engine/backends/sqlite_backend.py` (`791` L) | Imports no utilizados tras la extracción modular de Fase 5 (`contextmanager`, `datetime`, `engine` y 21 clases ORM no usadas en `queries.py`; `datetime` en `sqlite_backend.py`). | **Limpiado (`aecb56f`)**: eliminados manteniendo intactas las fachadas públicas `database.py` (`31` L) y `migrations.py` (`1448` L, necesaria para `Base.metadata.create_all()`) y `backends/base.py` (`DEFAULT_DB_PATH` re-exportado). |
| **Baja (Observada para Fase 7)** | `test/skills/test_skills_structure.py` (`test_data_skills_mirror_skills`) y estructura `tests/` plana | Un test (`data/skills/`) queda en `1 skipped` desde la consolidación de `skills/` en Fase 4, y `tests/` debe espejar `src/audicode/` bajo `test/`. | **Programado en Fase 7**: migrar `tests/` -> `test/` y retirar el test obsoleto. |
| **Informativa (Módulos activos modularizados)** | Core PIMS refactorizado en Fase 5:<br>- `src/audicode/app.py` (`924` L) + `core/lifecycle.py` (`259` L) + `api/middleware/app_middlewares.py` (`85` L)<br>- `database/`: `engine.py` (`90` L), `orm_models.py` (`726` L), `migrations.py` (`1448` L), `queries.py` (`184` L), `database.py` (`31` L)<br>- `web/js/features/consent/`: `consent_app.js` (`575` L) + `11` módulos ES (`33`–`511` L)<br>- `web/css/features/consent/`: `7` parciales (`143`–`1011` L) | Imports rotos detectados en `app.py` al arrancar Docker con `AUTH_ENABLED=true` (`BaseHTTPMiddleware` y `_asyncio`) fueron corregidos en `7e6c574`. | **Verificado**: `import audicode.app` (`AUTH_ENABLED=true`) + `144 passed, 1 skipped` + `audicode:fase5` OK. |

---

## 2. Registro de Deuda Técnica (`/ponytail-debt`)

- Escaneo automatizado ejecutado sobre el repositorio:
  ```bash
  git grep -nE '(#|//|/\*) ?(shortcut|ponytail):'
  ```
- **Resultado observado:** `0` marcadores `# shortcut:` / `// ponytail:` en `audicode/`.
- **Deuda arquitectónica explícitamente documentada** (ver [`DECISIONES.md`](./DECISIONES.md)):
  - `D2`: rotación pendiente de la API key histórica de Google Gemini presente en la historia previa de `data/app.db` (`git filter-repo` opcional para el usuario).
  - `D4`: coexistencia intencional del identificador heredado `odysseus` (`1,541` ocurrencias documentadas en Fase 0) con alias `AUDICODE_DATA_DIR`.
  - `D6` / `archive/`: retención temporal de `data_backup_pre_fase2/` (no trackeado) y `archive/` hasta confirmación de borrado.
  - `D8`: monolitos heredados del workbench Odysseus (`email_routes.py`, `agent_loop.py`, `cookbook_routes.py`, `builtin_actions.py`, `task_scheduler.py`, `web/css/base/style.css`).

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
