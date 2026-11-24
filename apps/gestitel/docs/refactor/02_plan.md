# Plan de Reestructuración — `GESTITEL` (Fase 0)

> **Estado:** Borrador para aprobación del usuario (NO ejecutado).
> **Rama prevista:** `refactor/estructura` (desde tag `pre-refactor` en el monorepo `/home/marco/Projects/Auditoria`).

---

## 1. Estructura Objetivo Refinada (Material Icon Theme)

```text
GESTITEL/
├── server/                        # backend FastAPI + artefacto web productivo servido
│   ├── app/
│   │   ├── main.py                # entrypoint FastAPI, CORS, montaje estáticos y lifespan
│   │   ├── config/                # settings (BASE_DIR, DATA_DIR, DATABASE_URL, STATIC_DIR)
│   │   ├── core/                  # seed_canonical_unsa, cargador inicial de dump, utilidades de dominio
│   │   ├── database/              # conexión/pool psycopg2, helpers SQL y normalizadores
│   │   ├── repository/            # DocumentRepo, ProcessRepo, AssetRepo, EvaluationMatrixRepo, AppraisalRangeRepo, ConsentRepo
│   │   ├── routes/                # routers por dominio: auth, consents, assets, processes, documents, arcop, audits, incidents, trainings, risk, gap, annex_a, catalogs, dashboard, ai_chat
│   │   ├── middleware/            # logging / CORS / request helpers si aplica
│   │   └── excel/                 # excel_io.py (o módulo en app/core/ si se prefiere evitar carpeta sin icono)
│   ├── public/                    # FRONTEND PRODUCTIVO ACTUAL (documentado, sin borrar hasta lograr paridad en client/)
│   │   ├── index.html             # antiguo static/index.html (411L + drawer IA + bridge)
│   │   ├── assets/                # index-CGN-Qghz.js, index-B7ou5k7V.css, marked.min.js
│   │   └── media/                 # documents/*.docx, logos/
│   ├── resource/
│   │   ├── template/              # 4 plantillas .xlsx oficiales
│   │   └── dump/                  # production_dump.json (requerido en runtime)
│   ├── test/                      # tests_templates.py + nuevos tests unitarios/contrato FastAPI (TestClient)
│   ├── requirements.txt
│   └── Dockerfile
├── client/                        # prototipo React/Vite en reconstrucción (NO sustituye aún a server/public/)
│   ├── src/
│   │   ├── components/            # Sidebar, NewConsentModal, AIAssistantDrawer
│   │   ├── features/              # consents/ (ConsentsModule.jsx)
│   │   ├── mock/                  # mockData.js
│   │   ├── theme/                 # index.css
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── public/
│   ├── index.html                 # antiguo index.html raíz (15L)
│   ├── package.json
│   ├── package-lock.json
│   ├── vite.config.js
│   └── dist/                      # 100% en .gitignore (sacado del control de versiones)
├── database/
│   ├── migrations/                # 01_init_gestitel_db.sql (esquema + datos iniciales Docker entrypoint)
│   ├── seeders/                   # 02_unsa_seeds.sql (si se separa)
│   └── archive/                   # antiguos init-db/legacy/* (01_schema.sql, 02_unsa_seeds.sql)
├── scripts/
│   └── generate_unsa_seeds.py
├── archive/
│   ├── README.md                  # justificación explícita de cada grupo archivado
│   ├── scripts/                   # patch_bundle.py, patch_server_*.py, fix_route_order.py, update_server_full*.py
│   ├── backup/                    # *.bak_pre2a, index-CGN-Qghz.js.bak
│   ├── dump/                      # annex_a_assessments_dump.json, annex_a_controls_dump.json
│   └── reverse/                   # index.formatted.js, index.min.js, index.html
├── docs/
│   ├── README.md
│   ├── architecture/              # capas backend, estado de paridad frontend, convenciones.md
│   ├── guides/                    # arranque local, Docker, reconstrucción client/
│   ├── refactor/                  # 00_baseline.md, 01_diagnostico.md, 02_plan.md, DECISIONES.md, resumen
│   ├── history/
│   └── images/                    # 23 PNGs de screenshots/ + 4 PNGs de raíz
├── docker-compose.yml
├── .env.example
├── .gitignore
└── .dockerignore
```

---

## 2. Fases de Ejecución, Commits Atómicos y Verificación

> **Verificación estándar al cierre de cada fase:**
> 1. `docker build -t gestitel:refactor-check ./GESTITEL` (o `./GESTITEL/server` tras Fase 3)
> 2. Arranque de la app (`uvicorn ... --port 8000` o `docker compose up -d postgres gestitel`)
> 3. Smoke checks HTTP: `GET /` (`200`, sirve HTML con `index-CGN-Qghz.js`), `GET /api/consents/` (`200`), `GET /api/assets/template/` (`200`, válido `.xlsx`), más `tests_templates.py` / `pytest` en Fase 7.
> 4. Tag de cierre `refactor-fase-N-gestitel`.

| Fase | Objetivo | Commits atómicos propuestos | Riesgos y mitigaciones | Criterio de éxito |
|---|---|---|---|---|
| **0-B. Baseline** | Capturar línea base antes de mover nada | `chore(gestitel): register pre-refactor baseline` + tag `pre-refactor` + rama `refactor/estructura` | **Riesgo:** ausencia de suite `pytest` automatizada en repo. **Mitigación:** registrar `docker build`, arranque `uvicorn` con fallback/DB y endpoints clave en `docs/refactor/00_baseline.md`. | `docs/refactor/00_baseline.md` guardado con evidencia de arranque y `docker build`. |
| **1. Higiene** | Limpiar raíz, sacar `dist/` de Git, archivar parches/backups/dumps no usados | 1) `chore(gestitel): untrack client dist/ and harden gitignore/dockerignore` <br>2) `chore(gestitel): move one-off patch scripts to archive/scripts` <br>3) `chore(gestitel): archive .bak backups, reverse/ and unused annex_a dumps` <br>4) `chore(gestitel): add .env.example` | **Riesgo crítico:** mover por error `production_dump.json` o `static/assets/*`. **Mitigación:** `production_dump.json` y `static/` NO se tocan en higiene salvo `.bak`; solo se archiva lo verificado con 0 referencias. | Raíz libre de `patch_*.py`, `update_*.py`, `fix_route_order.py`, `*.bak*`, `annex_a_*_dump.json`; `dist/` untracked; `docker build` + arranque verde. |
| **2. Documentación** | Crear `docs/` y consolidar 27 capturas PNG | 1) `docs(gestitel): create docs structure and unify screenshots in docs/images` | **Riesgo:** ninguno funcional. **Mitigación:** usar `git mv` en todas las imágenes. | 27 PNGs (`screenshots/` + raíz) en `docs/images/`; raíz sin `.png` sueltos. |
| **3. Movimiento estructural** | Reorganizar en `server/`, `client/`, `database/`, `scripts/` con `git mv` (**cero cambios de lógica**) | 1) `refactor(gestitel): move sql assets into database/ and update compose volumes` <br>2) `refactor(gestitel): move React prototype into client/` <br>3) `refactor(gestitel): move backend, templates, production_dump and static/ into server/` <br>4) `build(gestitel): update Dockerfile, local/root docker-compose.yml and launchers` | **Riesgo alto:** `server.py` resuelve `BASE_DIR`, `STATIC_DIR`, `DUMP_FILE`, `*.xlsx` relativos a `__file__`; además `docker-compose.yml` raíz y `run_linux.sh` / `run_windows.*` apuntan a `GESTITEL/Dockerfile`, `GESTITEL/init-db` y `uvicorn server:app`. **Mitigación:** ajustar solo rutas de configuración (`app/config/` o constantes) y actualizar `docker-compose.yml` raíz + lanzadores coordinadamente. | `docker compose build gestitel`, `uvicorn app.main:app` y `GET /` + `/api/assets/template/` + `/media/documents/POL-SGSI-UNSA-001.docx` todos 200 OK. |
| **4. Deduplicación** | Corregir rutas duplicadas y duplicidades SQL/XLSX documentadas | 1) `refactor(gestitel): deduplicate /api/assets/{export,template,import} routes after diff` <br>2) `docs(gestitel): document shared xlsx templates origin and SQL init-db strategy` | **Riesgo:** el segundo registro en `server.py` (L1070-1080) puede diferir sutilmente del primero (L958-968). **Mitigación:** hacer diff exacto entre ambos bloques, conservar el comportamiento correcto (sin alterar validación ni formato Excel) y verificar con `tests_templates.py`. | Cero rutas duplicadas en FastAPI (`len(routes) == len(set(routes))`); exports/imports xlsx funcionando. |
| **5. Modularización** | Descomponer `server.py` (2,339L) y `db.py` (824L) por capas | 1) `refactor(gestitel): extract server/app/config and startup dump loader` <br>2) `refactor(gestitel): split db.py into database/ connection and domain repositories` <br>3) `refactor(gestitel): split server.py into domain routers under server/app/routes/` <br>4) `refactor(gestitel): organize client/src/ into features/, mock/ and theme/` | **Riesgo:** romper contratos JSON esperados por el bundle compilado `index-CGN-Qghz.js` o por `audicode/core/consent_engine/backends.py`. **Mitigación:** mantener exactamente las mismas URLs (incluyendo trailing slashes `/`), status codes y payloads Pydantic/dict; modularizar un dominio por commit. | `server/app/main.py` < 200L; cada router y repo por dominio < 300L; 100% paridad API con bundle productivo y `audicode`. |
| **6. Pasada Ponytail** | Limpieza de código innecesario con evidencia | 1) `/ponytail-review` tras el diff de cada fase.<br>2) En Fase 6: `/ponytail-audit` sobre `GESTITEL/server/` y `GESTITEL/client/`, `/ponytail-debt` sobre marcadores `shortcut:`, y `/ponytail-gain` para referencia.<br>3) Commits atómicos `refactor(gestitel): simplify verified redundant code`. | **Guardrail:** no simplificar ni eliminar validaciones de entrada, manejo de errores de BD, lógica de consentimientos/ARCO-P ni compatibilidad con los endpoints que consume `audicode`. | Cero hallazgos *Must fix*; deuda documentada si existe. |
| **7. Tests y CI** | Crear suite `pytest` automatizada para API/templates y workflow CI | 1) `test(gestitel): add FastAPI TestClient unit and template contract tests under server/test/` <br>2) `ci(gestitel): add pytest and docker build checks in CI workflow` | **Riesgo:** `tests_templates.py` hoy requiere servidor corriendo en `:8000` y PostgreSQL. **Mitigación:** adaptarlo o complementarlo con `TestClient` + mocks/SQLite o servicio `postgres` en CI sin romper ejecución manual contra `:8000`. | `pytest` en `server/test/` pasa en verde sin requerir servicios externos manuales, más `docker compose up` validado. |
| **8. Cierre** | Documentación final, arquitectura y resumen | 1) `docs(gestitel): add final architecture diagrams, parity report and convenciones.md` <br>2) `docs(gestitel): add refactor summary and update README` | Asegurar consistencia de nombres con `audicode`. | `docs/architecture/convenciones.md`, diagramas, `docs/refactor/resumen_final.md` y `README.md` listos. |

---

## 3. Cómo se usará `ponytail` (verificado en v5.3.3)

- Se aplican los mismos comandos instalados en `/home/marco/.gemini/config/plugins/ponytail`:
  - `/ponytail-review` al cierre de cada fase sobre el diff recién creado.
  - `/ponytail-audit` en Fase 6 sobre todo `GESTITEL/` (excluyendo el bundle compilado `server/public/assets/*.js` y `archive/`).
  - `/ponytail-debt` para recoger marcadores `shortcut:` / `ponytail:`.
  - `/ponytail-gain` para consultar el tablero de referencia de Ponytail 5.

---

## 4. Decisiones Pendientes de Aprobación Humana (para `DECISIONES.md`)

1. **Conservar el bundle productivo (`server/public/`) vs reemplazar por `client/`:** Confirmado que `src/` no tiene paridad funcional (usa `mockData.js`, 0 endpoints reales y 10 módulos sin implementar). La recomendación conservadora es **mantener el bundle compilado como frontend oficial en `server/public/`** y dejar `client/` separado como base evolutiva. ¿De acuerdo?
2. **Versionado de SQL gigante (`01_init_gestitel_db.sql` 8,901L):** `docker-compose.yml` lo monta directamente para poblar PostgreSQL 16 al primer arranque. ¿Lo conservamos como `database/migrations/01_init_gestitel_db.sql` para garantizar reproducibilidad plug-and-play de Docker, o prefieres dividirlo en esquema + script generador? *(Recomendación conservadora: conservarlo en `database/migrations/` para no romper `docker compose up`).*
3. **Plantillas `.xlsx` duplicadas en ambos proyectos:** Existen copias idénticas en `audicode/data/templates/gestitel/` y en `GESTITEL/*.xlsx`. Al moverlas a `audicode/resource/template/gestitel/` y `GESTITEL/server/resource/template/`, ¿mantenemos copias locales para que cada Dockerfile sea autocontenido en su contexto de build? *(Recomendado: sí).*
4. **Nombre `server/` y `client/` vs `backend/` y `frontend/`:** Se propone `server/` y `client/` (iconos nativos PKief `folder-server` y `folder-client`, siguiendo el esquema recomendado). ¿Confirmado?
5. **Nombre `excel/` sin icono en Material Icon Theme:** ¿Aceptas `server/app/excel/` documentado en `DECISIONES.md`, o prefieres ubicar `excel_io.py` dentro de `server/app/core/` o `server/app/utils/`?
6. **Eliminación definitiva de `archive/` (`reverse/`, `patch_*.py`, `*.bak_pre2a`, `annex_a_*_dump.json`):** Por ahora pasan a `archive/` en Fase 1. ¿Deseas eliminarlos tras confirmar la Fase 7 o conservar `archive/` como respaldo histórico?
