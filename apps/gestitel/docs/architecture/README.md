# Arquitectura — `GESTITEL`

> Arquitectura por capas consolidada tras las Fases 1–8. Ver mapa de carpetas en [`convenciones.md`](./convenciones.md), paridad frontend en [`frontend_parity.md`](./frontend_parity.md) y decisiones en [`../refactor/DECISIONES.md`](../refactor/DECISIONES.md).

---

## Diagrama de Capas

```mermaid
flowchart TD
    SPA["SPA Productiva en /static (server/public/: index.html + index-CGN-Qghz.js + media/)"]
    PROTO["Prototipo Evolutivo React/Vite (client/src/: features/, components/, mock/)"]
    MAIN["Entrypoint FastAPI & Fallback SPA (server/app/main.py — 61L)"]
    ROUTES["15 Routers de Dominio (server/app/routes/: consents, assets, processes, documents, arcop, audits, incidents, risks, methodology, gap_annex, dashboard, catalogs, auth, ai_chat, trainings)"]
    CORE["Config, Estado y Utilidades (server/app/config/settings.py + core/: state, bootstrap, excel_io)"]
    REPO["Repositorios SQL por Dominio (server/app/repository/: consent, asset, document, methodology, process)"]
    DBCONN["Pool PostgreSQL & Fallback (server/app/database/connection.py)"]
    PG["PostgreSQL 16 (database/migrations/01_init_gestitel_db.sql + seeders/)"]

    SPA -->|"/api/*, /business/*, /media/*"| MAIN
    PROTO -.->|"Base futura sin /api/* en mock"| SPA
    MAIN --> ROUTES
    ROUTES --> CORE
    ROUTES --> REPO
    CORE --> DBCONN
    REPO --> DBCONN
    DBCONN --> PG
    CORE -.->|"Modo resiliente en memoria / dump JSON"| CORE
```

---

## Separación de Responsabilidades (`server/app/`)

1. **Entrada HTTP (`server/app/main.py` + `routes/`)**: `main.py` (`61` líneas) configura FastAPI, CORS, el evento startup (`sync_from_postgres()`), el montaje de `ALL_ROUTERS` (`15` routers = `134` rutas de dominio) y las `3` rutas de archivos multimedia, assets y fallback SPA (`137` rutas únicas sin duplicados).
2. **Núcleo y Configuración (`config/` + `core/`)**: `settings.py` centraliza las rutas absolutas (`server/public`, `server/resource/template`, `server/resource/dump`) y `DATABASE_URL`. `state.py` mantiene las estructuras en memoria para modo resiliente sin PostgreSQL y el cálculo de tasación de activos; `bootstrap.py` sincroniza desde Postgres o `production_dump.json`; `excel_io.py` gestiona las 4 plantillas `.xlsx` oficiales (`Plantilla`).
3. **Acceso a Datos (`database/` + `repository/`)**: `connection.py` administra el pool `psycopg2` con degradación segura cuando `psycopg2`/PostgreSQL no están disponibles, delegando la persistencia en `ConsentRepo`, `AssetRepo`, `DocumentRepo`, `ProcessRepo`, `MethodologyRepo` y `AppraisalRangeRepo`.
4. **Frontends (`server/public/` vs `client/`)**: ver [`frontend_parity.md`](./frontend_parity.md).

---

## Documentación Relacionada

- [Convenciones de carpetas Material Icon Theme](./convenciones.md)
- [Análisis de paridad Frontend](./frontend_parity.md)
- [Índice general de documentación](../README.md)
- [Diagnóstico técnico](../refactor/01_diagnostico.md) · [Plan de reestructuración](../refactor/02_plan.md) · [Auditoría Ponytail](../refactor/03_ponytail_audit.md) · [Resumen final](../refactor/resumen_final.md)
