# Convenciones de Estructura y Nomenclatura — `GESTITEL`

> Estructura de carpetas alineada con **Material Icon Theme (PKief)** para VS Code y homologada con el vocabulario común de `audicode`.

---

## 1. Mapa de Carpetas (`Material Icon Theme`)

| Carpeta | Reconocimiento PKief | Rol arquitectónico | Qué va | Qué NO va |
| :--- | :--- | :--- | :--- | :--- |
| `server/` | `folder-server` | Servicio backend FastAPI y bundle estático productivo | `app/`, `public/`, `resource/`, `test/`, `Dockerfile` | Prototipo React sin compilar (`client/`) |
| `server/app/` | `folder-app` | Paquete Python de la aplicación | `config/`, `core/`, `database/`, `repository/`, `routes/`, `main.py` | Scripts ad-hoc o SQL masivos |
| `server/app/config/` | `folder-config` | Rutas del sistema y configuración de BD | `settings.py` | Lógica de rutas HTTP o acceso SQL |
| `server/app/core/` | `folder-core` | Estado en memoria, arranque y utilidades Excel | `state.py`, `bootstrap.py`, `excel_io.py` | Endpoints FastAPI |
| `server/app/database/` | `folder-database` | Pool de conexiones PostgreSQL y normalizadores | `connection.py` | Consultas de negocio específicas por dominio |
| `server/app/repository/` | `folder-repository` | Repositorios SQL por dominio PIMS/SGSI | `asset_repo.py`, `consent_repo.py`, `document_repo.py`, `methodology_repo.py`, `process_repo.py` | Routers HTTP o lógica de respuestas JSON |
| `server/app/routes/` | `folder-routes` | Endpoints HTTP agrupados por dominio (`APIRouter`) | `15` routers de dominio + `__init__.py` (`ALL_ROUTERS`) | Consultas SQL directas o estado global |
| `server/public/` | `folder-public` | Bundle productivo compilado (`index.html`, `assets/`) y multimedia (`media/`) | `index.html`, `assets/index-CGN-Qghz.js`, `assets/index-B7ou5k7V.css`, `media/documents/` | Código JSX sin compilar |
| `server/resource/` | `folder-resource` | Plantillas Excel y dump semilla offline | `resource/template/*.xlsx`, `resource/dump/production_dump.json` | Datos modificados durante tests |
| `server/test/` | `folder-test` | Suite automatizada `pytest` + pruebas de contrato | `tests_templates.py`, `test_api_contract.py` | Artefactos compilados o dumps temporales |
| `client/` | `folder-client` | Prototipo React/Vite evolutivo | `src/`, `public/`, `package.json`, `vite.config.js` | Archivos backend Python |
| `client/src/features/` | `folder-features` | Módulos UI por dominio | `consents/ConsentsModule.jsx` | Mocks de prueba |
| `client/src/components/` | `folder-components` | Componentes compartidos de interfaz | `Sidebar.jsx`, `NewConsentModal.jsx`, `AIAssistantDrawer.jsx` | Reglas de API |
| `client/src/mock/` | `folder-mock` | Datos simulados locales del prototipo | `mockData.js` | Secretos o datos productivos reales |
| `client/src/theme/` | `folder-theme` | Estilos globales Tailwind/CSS | `index.css` | Lógica de negocio React |
| `database/` | `folder-database` | Artefactos SQL del proyecto | `migrations/`, `seeders/`, `archive/` | Código Python de servidor |
| `database/migrations/` | `folder-migrations` | Script inicial PostgreSQL montado por Compose | `01_init_gestitel_db.sql` | Dumps obsoletos |
| `database/seeders/` | `folder-seeders` | Semillas SQL dedicadas | `02_seed_consents_unificado.sql` | Scripts Python CLI |
| `scripts/` | `folder-scripts` | Scripts de soporte y carga | `populate_db.py` | Routers FastAPI |
| `docs/` | `folder-docs` | Documentación técnica y capturas | `README.md`, `architecture/`, `guides/`, `history/`, `images/`, `refactor/` | Código fuente ejecutable |
| `archive/` | `folder-archive` | Scripts one-off, respaldos y dumps históricos | `backup/`, `dump/`, `reverse/`, `scripts/` | Dependencias activas |
| `.github/workflows/` | `folder-gh-workflows` | Pipeline de CI GitHub Actions | `ci.yml` | Credenciales |

---

## 2. Vocabulario Compartido y Excepciones Documentadas

- Vocabulario alineado con `audicode`: `config/`, `core/`, `database/`, `routes/`, `resource/`, `scripts/`, `docs/`, `test/`, `archive/`.
- **Excepciones documentadas (`DECISIONES.md#D6`)**:
  - `excel_io.py` reside dentro de `server/app/core/` (evitando una carpeta `excel/` sin icono PKief).
  - `docs/architecture/`, `docs/guides/` y `docs/refactor/` se mantienen por claridad documental entre arquitectura vigente, guías de usuario y bitácora de reestructuración.
