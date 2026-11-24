# Plan de Reestructuración — `audicode` (Fase 0)

> **Estado:** Borrador para aprobación del usuario (NO ejecutado).
> **Rama prevista:** `refactor/estructura` (desde tag `pre-refactor` en el monorepo `/home/marco/Projects/Auditoria`).

---

## 1. Estructura Objetivo Refinada (Material Icon Theme)

```text
audicode/
├── src/
│   └── audicode/                  # paquete único importable (src-layout)
│       ├── __init__.py
│       ├── app.py                 # factory FastAPI y montaje de routers
│       ├── api/
│       │   ├── routes/            # routers por dominio (auth, chat, consent, document, email, skills, ...)
│       │   ├── middleware/        # middleware.py, request_guard.py
│       │   └── guard/             # auth.py, api_key_manager.py
│       ├── core/                  # config, constants, exceptions, mode_config, log_safety, platform_compat, runtime_paths
│       ├── database/              # database.py, models.py, session_manager.py, atomic_io.py, secret_storage.py
│       ├── features/              # lógica de negocio por dominio
│       │   ├── consent_engine/    # backends, deterministic_handlers, document_auditor, router, rules, verifier, schemas...
│       │   ├── search/            # core, providers, content, ranking, query, cache, analytics
│       │   ├── memory/            # memory, memory_vector, memory_extractor, memory_provider, service
│       │   ├── skills/            # skills, skill_format, skill_extractor, skill_importer
│       │   ├── research/          # research_handler, deep_research, research_utils
│       │   ├── docs/              # document_processor, document_actions, pdf_*, office_doc, markitdown_runtime
│       │   ├── stt/  tts/  youtube/  hwfit/  shell/
│       │   └── ...                # rag_*, caldav_*, email_thread_parser, etc.
│       ├── agent/                 # agent_loop, builtin_actions, tool_policy, tool_schemas, tool_parsing, tool_execution, tools/
│       ├── mcp/                   # mcp_manager, mcp_oauth, builtin_mcp, servers/ (consent_pims, email, image_gen, memory, rag)
│       ├── integrations/          # companion/, claude/, codex/, integrations.py
│       └── utils/                 # text_helpers, url_safety, user_time, optional_deps...
├── web/                           # frontend servido en /static (o rutas compatibles)
│   ├── index.html
│   ├── login.html
│   ├── manifest.json
│   ├── sw.js
│   ├── js/
│   │   ├── core/                  # app.js (modularizado), init, storage, platform, keyboard-shortcuts
│   │   ├── ui/                    # modalManager, modalSnap, dragSort, spinner, a11y, markdown, ...
│   │   ├── utils/                 # langIcons, emojiShortcodes, censor, ...
│   │   └── features/              # consent/ (consent_app.js), chat/, cookbook/, email/, document/, gallery/, calendar/, settings/
│   ├── css/
│   │   ├── base/
│   │   ├── layout/
│   │   ├── theme/
│   │   └── features/              # consent_app.css + módulos extraídos de style.css
│   ├── lib/                       # vendor minificado aislado (*.min.js)
│   ├── font/
│   ├── images/                    # iconos, logos, fondos
│   └── favicon/                   # icon.ico
├── skills/                        # ÚNICA fuente de verdad de skills SK-C*
├── resource/
│   ├── template/gestitel/         # 4 plantillas .xlsx oficiales
│   └── seeders/unsa/              # datasets sintéticos JSON/CSV/XLSX
├── config/                        # searxng/settings.yml
├── scripts/
│   ├── cli/                       # odysseus* (o audicode-* si se aprueba), _lib/, _completion/
│   ├── dev/                       # check-docker-gpu.sh, index_documents.py, etc.
│   └── seeders/                   # generar_dataset_unsa.py, validar_dataset.py, medir_fase2.py
├── desktop/                       # audicode_desktop.py, launcher.py, audicode.spec, AudiCode_Desktop.bat, build_windows.ps1
├── test/                          # espejo de src/audicode/
│   ├── conftest.py
│   ├── api/
│   ├── consent_engine/
│   ├── features/
│   ├── e2e/
│   └── ...
├── docs/
│   ├── README.md
│   ├── architecture/              # visión general, capas, convenciones.md, diagramas
│   ├── guides/                    # instalación, desarrollo, despliegue
│   ├── api/
│   ├── refactor/                  # 00_baseline.md, 01_diagnostico.md, 02_plan.md, DECISIONES.md, resumen
│   ├── history/                   # fase0/ (NOTAS_FASE0.md), fase2/ (guion, metricas, normativa)
│   └── images/                    # capturas unificadas (antes/después, fase2)
├── archive/                       # artefactos históricos o dudosos con README.md explicativo
├── temp/                          # runtime por defecto (db, log, uploads, cache, _usage.json) — 100% en .gitignore
├── .github/workflows/             # ci.yml, release.yml
├── Dockerfile                     # en audicode/ (o docker/ si se unifica; se mantiene aquí para compatibilidad con compose raíz)
├── docker-compose.yml
├── pyproject.toml
├── requirements*.txt
├── uv.lock
├── .env.example
├── .gitignore
└── .dockerignore
```

---

## 2. Fases de Ejecución, Commits Atómicos y Verificación

> **Verificación estándar al cierre de cada fase:**
> 1. `rtk audicode/.venv/bin/pytest -q` (100% verde)
> 2. `docker build -t audicode:refactor-check ./audicode`
> 3. Arranque efímero de app (`uvicorn ... --port 7000` o contenedor) + smoke check `GET /api/version` (`200`) y `GET /api/ce/health` (`200`)
> 4. Tag de cierre `refactor-fase-N-audicode` (o conjunto por fase según decisión de monorepo).

| Fase | Objetivo | Commits atómicos propuestos | Riesgos y mitigaciones | Criterio de éxito |
|---|---|---|---|---|
| **0-B. Baseline** | Capturar línea base antes de tocar código | `chore(audicode): register pre-refactor baseline metrics` + tag `pre-refactor` + rama `refactor/estructura` | **Riesgo:** trabajar sobre `main`. **Mitigación:** crear rama y tag antes de cualquier edición. | `docs/refactor/00_baseline.md` con salida real de `pytest` (145 passed), `docker build` y arranque HTTP 200. |
| **1. Higiene** | Sacar runtime/secretos del tracking Git, limpiar raíz y `.bak` | 1) `chore(audicode): harden gitignore and dockerignore for temp runtime` <br>2) `chore(audicode): untrack data/app.db and configure temp runtime dir` <br>3) `chore(audicode): archive root scratch dumps and obsolete backups` <br>4) `chore(audicode): move one-off scripts to archive and classify scripts/` | **Riesgo:** romper arranque sin `data/app.db` o romper `backends.py:L19` (`DEFAULT_DB_PATH`). **Mitigación:** inicializar esquema vacío automáticamente si no existe DB y hacer que `backends.py` use `constants.APP_DB` (manteniendo `CONSENT_SQLITE_PATH`). **Seguridad:** documentar rotación de clave Gemini de `app.db`. | Raíz limpia sin `temp_sge.js`, `yge_dump.js`, `baseline_pytest.txt`; `git ls-files` sin `.db`, `.env` ni `.app_key`; `pytest` + `docker build` verdes. |
| **2. Documentación** | Unificar `docs/` e historial/capturas | 1) `docs(audicode): scaffold docs structure and move history/fase0-fase2` <br>2) `docs(audicode): consolidate screenshots into docs/images` | **Riesgo:** enlaces rotos en Markdowns de `docs/fase2/`. **Mitigación:** actualizar rutas relativas con `git mv` + grep de `.png`. | `screenshots/`, `docs/fase2/` y `assets/screenshot.png` consolidados en `docs/`; cero archivos `.png` sueltos de evidencia fuera de `docs/images/` o `web/images/`. |
| **3. Movimiento estructural** | Migrar código a `src/audicode/`, `web/`, `resource/`, `desktop/` con `git mv` (**cero cambios de lógica**) | 1) `refactor(audicode): move desktop packaging to desktop/ and update spec` <br>2) `refactor(audicode): move data/templates and synthetic to resource/` <br>3) `refactor(audicode): migrate backend packages into src/audicode/ src-layout` <br>4) `refactor(audicode): move frontend static/ to web/ and update mounts & sw.js` <br>5) `build(audicode): update pyproject.toml, Dockerfile, compose and CI paths` | **Riesgo alto:** imports rotos por cambio de `BASE_DIR`, `STATIC_DIR`, `PYTHONPATH`, y tests que importan `app` o `core.*` directamente. **Mitigación:** configurar `pyproject.toml` (`pythonpath = ["src"]` + editable install `pip install -e .`), actualizar `uvicorn audicode.app:app`, `conftest.py` y `audicode.spec` en el mismo paso lógico. No cambiar lógica de negocio ni seguridad. | `python -c "import audicode.app"` exitoso, 145 tests en verde, `docker build` + `/api/ce/health` OK, frontend carga `/` y `/login.html` sin 404. |
| **4. Deduplicación** | Eliminar shims muertos, unificar `skills/` y resolver divergencias con diff | 1) `refactor(audicode): consolidate skills/ as single source of truth (remove data/skills)` <br>2) `refactor(audicode): remove dead src.exceptions shim` <br>3) `refactor(audicode): unify database and constants modules` <br>4) `refactor(audicode): consolidate search, youtube and memory modules` <br>5) `refactor(audicode): remove legacy flat route shims in favor of domain packages` <br>6) `refactor(audicode): reconcile src/research_handler vs services/research after diff` <br>7) *(si aplica)* `refactor(audicode): audit url_safety vs url_security` | **Riesgo alto:** `src/research_handler.py` (991L) y `services/research/research_handler.py` (485L) divergen; `test_mcp_and_api.py:L337` chequea `data/skills/`. **Mitigación:** generar diff completo en `DECISIONES.md`, fusionar cualquier mejora útil antes de borrar, y actualizar la ruta en el test solo tras consenso. | Cero módulos duplicados entre `core/`, `features/` y `routes/`; `skills/` única fuente de verdad; 100% tests verdes. |
| **5. Modularización** | Dividir archivos > 800 líneas por responsabilidad (1 commit por archivo) | Un commit por módulo refactorizado: <br>- Backend prioridad PIMS/Core: `database.py` (2,405L → engine + repositorios por dominio), `app.py` (1,275L → lifespan + app factory + middleware setup), `backends.py` (883L → SQLiteBackend / GestitelRestBackend), `agent_loop.py` (4,067L), `llm_core.py` (2,561L), `builtin_actions.py` (2,776L), `task_scheduler.py` (2,604L), routers >1,500L (`email_routes`, `cookbook_routes`, `model_routes`, `gallery_routes`, `document_routes`, `shell_routes`, `skills_routes`, `chat_routes`, `calendar_routes`). <br>- Frontend: dividir `consent_app.js` (2,813L) y `consent_app.css` (2,494L) + organizar `web/js/features/` y `web/css/` (y decidir si se conserva o archiva el Workbench Odysseus heredado). | **Riesgo alto:** regresiones sutiles al partir `agent_loop.py` o `consent_app.js`; tocar validación/PII. **Mitigación:** prohibido alterar lógica de validación/PII/consentimiento; dividir solo por cohesión estructural manteniendo fachadas de re-export internas durante el corte y verificando UI con Playwright/curl tras dividir `consent_app.*`. | Ningún archivo activo supera límites críticos sin justificación; UI PIMS (`/`) idéntica visual y funcionalmente. |
| **6. Pasada Ponytail** | Auditoría de minimalismo, código muerto y deuda técnica | 1) Durante Fases 1–5: ejecutar `/ponytail-review` sobre el diff de cada fase antes de etiquetar.<br>2) En Fase 6: ejecutar `/ponytail-audit` sobre `audicode/`, `/ponytail-debt` para inventariar marcadores `shortcut:` / `ponytail:`, y `/ponytail-gain` para consultar la referencia de benchmark.<br>3) Commits atómicos `refactor(audicode): prune dead code verified by ponytail-audit` | **Guardrail obligatorio:** NUNCA recortar validación en fronteras de confianza, controles de seguridad, reglas PII/consentimiento (`consent_engine/`), manejo de pérdida de datos ni accesibilidad (`a11y.js`). Cada eliminación exige evidencia previa (`grep` + tests). | Cero hallazgos *Must fix*; código muerto eliminado con evidencia; `PONYTAIL-DEBT.md` o sección en `DECISIONES.md` sin ítems `no-trigger`. |
| **7. Tests y CI** | Reorganizar `test/` en espejo de `src/audicode/` y actualizar CI | 1) `test(audicode): mirror src/audicode layout under test/` <br>2) `ci(audicode): update ci.yml and release.yml for src-layout and test/ path` | **Riesgo:** `tests/test_support_files.py:L28` valida literalmente `testpaths == ["tests"]`. **Mitigación:** actualizar `pyproject.toml` (`testpaths = ["test"]`) y el test espejo en el mismo commit. | `pytest` descubre y pasa toda la suite bajo `test/`; `ci.yml` y `docker compose up` operativos. |
| **8. Cierre** | Documentación final, arquitectura y resumen | 1) `docs(audicode): add final architecture diagrams and convenciones.md` <br>2) `docs(audicode): finalize refactor summary and README tree` | Garantizar enlace desde `README.md` y tabla exacta antes/después. | `docs/architecture/convenciones.md`, diagramas, `docs/refactor/resumen_final.md` y `README.md` completos. |

---

## 3. Cómo se usará `ponytail` (verificado en v5.3.3)

- **Plugin instalado:** `ponytail` v5.3.3 en `/home/marco/.gemini/config/plugins/ponytail` (`6` skills + `6` slash commands).
- **Uso por comando:**
  - `/ponytail` (`lite | full | ultra | off`): modo de trabajo minimalista (por defecto `full`).
  - `/ponytail-review`: revisión de calidad sobre el diff de cada fase (detecta bugs, riesgos de seguridad/carga, código muerto y duplicación; no modifica archivos).
  - `/ponytail-audit`: auditoría completa del repositorio rankeada en *Must fix / Should fix / Nice to have* (solo reporte, no edita código).
  - `/ponytail-debt`: recolecta comentarios `shortcut:` / `ponytail:` en un ledger de deuda técnica detectando los que no tienen trigger (`no-trigger`).
  - `/ponytail-gain`: muestra el tablero de referencia del benchmark oficial de Ponytail 5 (nota del propio skill: no inventa porcentajes propios por repo).

---

## 4. Decisiones Pendientes de Aprobación Humana (para `DECISIONES.md`)

1. **Topología Git (monorepo vs repos separados):** ¿Trabajamos con una sola rama `refactor/estructura` en `/home/marco/Projects/Auditoria` (afectando `audicode/`, `GESTITEL/` y el `docker-compose.yml` raíz) y tags `refactor-fase-N`, o prefieres dividirlos en repos independientes? *(Opción conservadora: rama única `refactor/estructura` en el monorepo actual).*
2. **Rotación de clave Gemini y `data/app.db` en Git:** `audicode/data/app.db` contiene una `api_key` cifrada de Google Gemini en `model_endpoints` y datos PIMS en el historial Git. ¿Confirmas sacarlo de Git desde Fase 1 y rotar esa API key? ¿Deseas reescribir historial (`git filter-repo`) o solo retirarlo de `HEAD`?
3. **Frontend Workbench Odysseus heredado (`static/app.js`, `static/style.css` 39.7kL, `static/js/` 154 archivos):** En modo por defecto (`AUDICODE_MODE=consent`), `index.html` solo usa `static/consent/*`. ¿Modularizamos y conservamos el Workbench Odysseus bajo `web/` (compatible con `AUDICODE_MODE=full`), o prefieres archivarlo bajo `archive/`?
4. **Renombrado de herencia `"odysseus"` (1,541 ocurrencias en 170 archivos):** ¿Autorizas renombrar `scripts/odysseus-*` y `integrations/*/skills/odysseus` a `audicode-*`, manteniendo compatibilidad hacia atrás para `ODYSSEUS_DATA_DIR` y headers `X-Odysseus-*` mediante alias?
5. **Carpetas sin icono en Material Icon Theme:** ¿Apruebas mantener `mcp`, `consent_engine`, `companion`, `codex`, `architecture`, `guides` y `refactor` documentadas en `DECISIONES.md` y `docs/architecture/convenciones.md`?
