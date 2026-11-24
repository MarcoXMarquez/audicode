# Arquitectura — `audicode`

> Visión estructural consolidada tras las Fases 1–8 de la reestructuración. Convenciones de carpetas en [`convenciones.md`](./convenciones.md) e histórico de decisiones en [`../refactor/DECISIONES.md`](../refactor/DECISIONES.md).

---

## Diagrama de Capas

```mermaid
flowchart TD
    UI["Frontend PIMS ES Modules & CSS (web/index.html + web/js/features/consent/ + web/css/features/consent/)"]
    MW["Middleware & Guardias (api/middleware/ + api/guard/auth.py)"]
    APP["Entrypoint FastAPI (src/audicode/app.py + core/lifecycle.py)"]
    ROUTES["Routers de Dominio (src/audicode/api/routes/)"]
    CE["Consent Engine PIMS (src/audicode/features/consent_engine/: rules, verifier, audit_gate, router)"]
    FEAT["Features & Agent (src/audicode/features/ + agent/ + mcp/servers/consent_pims_server.py)"]
    BACKENDS["Backends PIMS (backends/sqlite_backend.py + backends/gestitel_backend.py)"]
    DB["Persistencia ORM SQLite (src/audicode/database/: engine, orm_models, migrations, queries, database facade)"]
    UTILS["Utilidades y Seguridad URL (src/audicode/utils/: url_safety, url_security)"]
    EXT["Integración GESTITEL (:8000 / PostgreSQL)"]

    UI -->|"/api/ce/*, /api/chat, /static/*"| MW
    MW --> APP
    APP --> ROUTES
    ROUTES --> CE
    ROUTES --> FEAT
    FEAT --> CE
    CE --> BACKENDS
    BACKENDS --> DB
    BACKENDS -.->|"HTTP Sync (consent_engine/backends/gestitel_backend.py)"| EXT
    ROUTES --> UTILS
    FEAT --> UTILS
```

---

## Capas y Responsabilidades

1. **Presentación (`web/`)**: Interfaz PIMS en ES modules (`web/js/features/consent/`) compuesta por `consent_app.js` (orquestador), `state.js`, `api.js`, `copilot.js`, `modals.js`, `icons.js` y `views/{compliance,findings,consents,processes,documents,auditor}.js`, junto con estilos modulares en `web/css/features/consent/`.
2. **Entrada HTTP y Seguridad (`src/audicode/api/`)**: `app.py` (orquestador), `core/lifecycle.py`, `api/middleware/{middleware,request_guard,app_middlewares}.py`, `api/guard/auth.py` y routers por dominio en `api/routes/`.
3. **Dominio PIMS (`src/audicode/features/consent_engine/`)**: Motor determinista de 18 reglas (`rules.py`), verificador de evidencia (`verifier.py`), compuerta Audit-on-Write (`audit_gate.py`), enrutador agéntico (`router.py`, `deterministic_handlers.py`, `semantic_parser.py`) y auditor documental (`document_auditor.py`).
4. **Persistencia (`src/audicode/database/` y `backends/`)**: División en `engine.py`, `orm_models.py`, `migrations.py` y `queries.py` detrás de la fachada `database.py`, además de `LocalSQLiteBackend` y `GestitelBackend` para los registros PIMS.
5. **Calidad y Verificación (`test/` y `skills/`)**: `skills/` es la fuente única de verdad de los 8 skills PIMS/privacidad; `test/` espeja la estructura de `src/audicode/` (`api/`, `consent_engine/`, `core/`, `skills/`).

---

## Documentación Relacionada

- [Convenciones de carpetas Material Icon Theme](./convenciones.md)
- [Índice general de documentación](../README.md)
- [Diagnóstico inicial](../refactor/01_diagnostico.md) · [Plan de reestructuración](../refactor/02_plan.md) · [Auditoría Ponytail](../refactor/03_ponytail_audit.md) · [Resumen final](../refactor/resumen_final.md)
