# Registro de Decisiones de Reestructuración — `GESTITEL`

> Decisiones aprobadas para la ejecución conservadora de la reestructuración en `GESTITEL/`.

---

## D1. Topología Git (Monorepo)
- **Contexto:** `GESTITEL/` y `audicode/` comparten el mismo repositorio Git (`/home/marco/Projects/Auditoria`, remoto `AuditoriaTIF.git`), el mismo `docker-compose.yml` raíz y lanzadores raíz (`run_linux.sh`, `run_windows.*`).
- **Decisión:** Trabajar sobre una única rama `refactor/estructura` en el monorepo, partiendo del tag `pre-refactor` y etiquetando hitos por fase (`refactor-fase-N`).

## D2. Conservación del Bundle Productivo (`server/public/`) frente a `client/` (`src/`)
- **Contexto:** La auditoría de Fase 0 verificó que `src/` (React/Vite) usa datos mock locales (`mockData.js`), tiene 0 llamadas a `/api/*` y 10 módulos del sidebar inactivos, mientras `static/index.html` + `static/assets/{index-CGN-Qghz.js,index-B7ou5k7V.css,marked.min.js}` implementa el sistema PIMS completo en producción.
- **Decisión:** Conservar el bundle compilado como artefacto oficial servido por el backend bajo `server/public/` (sin borrarlo ni reemplazarlo por `client/`). Mover el prototipo `src/` a `client/` como base evolutiva futura y retirar `dist/` del tracking de Git.

## D3. Estrategia SQL (`01_init_gestitel_db.sql`)
- **Contexto:** `init-db/01_init_gestitel_db.sql` (8,901 líneas, dump `pg_dump` PostgreSQL 16.15 con 73 tablas y `COPY`) es montado por `docker-compose.yml` en `/docker-entrypoint-initdb.d:ro`.
- **Decisión:** Conservar `01_init_gestitel_db.sql` versionado bajo `database/migrations/` para preservar la reproducibilidad plug-and-play de `docker compose up`, moviendo `init-db/legacy/` a `database/archive/`.

## D4. Copias Locales de Plantillas `.xlsx`
- **Contexto:** Las 4 plantillas `.xlsx` oficiales tienen SHA-256 idéntico en `GESTITEL/` y en `audicode/`.
- **Decisión:** Mantener una copia autocontenida en `GESTITEL/server/resource/template/` (y en `audicode/resource/template/gestitel/`) para que ambos contextos `Dockerfile` sigan siendo independientes.

## D5. Vocabulario `server/` y `client/` (Material Icon Theme)
- **Contexto:** Tanto `server`/`client` como `backend`/`frontend` poseen iconos nativos en PKief Material Icon Theme (`folder-server`, `folder-client`).
- **Decisión:** Adoptar `server/` y `client/` para alinearse exactamente con la estructura recomendada y mantener consistencia visual.

## D6. Ubicación de `excel_io.py` y Nombres sin Icono PKief
- **Contexto:** El catálogo PKief no incluye un icono específico para `excel/`, `architecture/`, `guides/` ni `refactor/`.
- **Decisión:**
  - Colocar `excel_io.py` dentro de `server/app/core/excel_io.py` (evitando crear una carpeta `excel/` de un solo archivo sin icono en PKief; `core/` sí tiene `folder-core`).
  - Mantener `architecture/`, `guides/` y `refactor/` bajo `docs/` por claridad documental, documentándolo en `docs/architecture/convenciones.md`.

## D7. Política sobre `archive/`
- **Contexto:** Scripts de parcheo (`patch_*.py`, `update_server_*.py`, `fix_route_order.py`), backups `.bak_pre2a`, `reverse/` y `annex_a_*_dump.json` no tienen referencias en runtime.
- **Decisión:** Moverlos a `GESTITEL/archive/` (con `archive/README.md`) durante Fase 1 en lugar de eliminarlos directamente; su borrado definitivo requerirá confirmación explícita al cierre de la Fase 7.
