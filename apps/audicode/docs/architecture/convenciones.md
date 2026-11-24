# Convenciones de Estructura y Nomenclatura — `audicode`

> Vocabulario de carpetas alineado con **Material Icon Theme (PKief)** para VS Code y compartido de forma consistente con `GESTITEL`.

---

## 1. Mapa de Carpetas (`Material Icon Theme`)

| Carpeta | Reconocimiento PKief | Rol arquitectónico | Qué va | Qué NO va |
| :--- | :--- | :--- | :--- | :--- |
| `src/audicode/` | `folder-src` | Código fuente importable (`src`-layout) | Paquete principal `audicode` | Scripts sueltos de un solo uso ni estáticos web |
| `src/audicode/api/` | `folder-api` | Capa de entrada HTTP/WS | `routes/`, `middleware/`, `guard/` | Reglas de negocio de consentimiento ni consultas SQL directas |
| `src/audicode/routes/` *(bajo `api/`)* | `folder-routes` | Routers FastAPI por dominio | Routers de dominio (`chat`, `consent_agent`, `contacts`, `gallery`, `history`, `memory`, `research`, etc.) | Modelos ORM o configuración global |
| `src/audicode/middleware/` *(bajo `api/`)* | `folder-middleware` | Interceptores ASGI/HTTP | `middleware.py`, `request_guard.py`, `app_middlewares.py` | Lógica de negocio por endpoint |
| `src/audicode/guard/` *(bajo `api/`)* | `folder-guard` | Control de acceso | `auth.py`, gestión de sesiones y usuarios | Reglas PIMS o SSRF genérico |
| `src/audicode/core/` | `folder-core` | Núcleo de configuración y ciclo de vida | `constants.py`, `exceptions.py`, `lifecycle.py`, `runtime_paths.py`, `app_initializer.py` | Routers HTTP o lógica específica de UI |
| `src/audicode/database/` | `folder-database` | Persistencia ORM y sesiones SQLite | `engine.py`, `orm_models.py`, `migrations.py`, `queries.py`, `database.py`, `session_manager.py` | Endpoints HTTP ni binarios `.db` trackeados |
| `src/audicode/features/` | `folder-functions` / `folder-app` | Módulos funcionales / lógica de negocio | `consent_engine/`, `skills/`, `rag/`, `memory/`, `research/`, `docs/`, `email/`, `search/`, `youtube/` | Código HTTP FastAPI o vistas JS/CSS |
| `src/audicode/agent/` | `folder-robot` (alias) | Orquestación agéntica y herramientas | `agent_loop.py`, `ai_interaction.py`, `tool_execution.py`, `tools/`, `agent_tools/` | Persistencia directa sin pasar por servicios |
| `src/audicode/utils/` | `folder-utils` | Utilidades transversales puras | `text_helpers.py`, `url_safety.py`, `url_security.py`, `optional_deps.py`, `user_time.py` | Cajón de sastre con lógica de dominio |
| `src/audicode/integrations/` | `folder-plugin` | Adaptadores de proveedores externos | `integrations.py`, adaptadores Claude/Codex/Companion | Secretos o credenciales |
| `integrations/` *(raíz)* | `folder-plugin` | Empaquetado de integraciones CLI externas | `claude/`, `codex/` | Lógica Python del servidor |
| `desktop/` | `folder-desktop` | Empaquetado de escritorio y proxy | `audicode_desktop.py`, `launcher.py`, `audicode.spec`, `diffusion_server.py` | Lógica del motor PIMS |
| `config/` | `folder-config` | Configuración declarativa estática | `searxng/settings.yml` | Variables `.env` privadas reales |
| `resource/` | `folder-resource` | Recursos estáticos y plantillas oficiales | `resource/template/gestitel/*.xlsx`, `resource/seeders/unsa/` | Datos mutables de runtime |
| `skills/` | `folder-skills` (alias) | Fuente única de verdad de skills PIMS | `SKILL.md`, `scripts/`, `evals/` por cada skill | Copias duplicadas en `data/skills/` |
| `web/` | `folder-public` / `folder-views` | Frontend web servido en `/static` | `index.html`, `login.html`, `css/`, `js/`, `images/`, `font/`, `favicon/`, `lib/` | Código servidor Python o datos `.db` |
| `web/css/` / `web/js/` | `folder-css` / `folder-javascript` | Estáticos frontend divididos por feature | `css/features/consent/`, `js/features/consent/` | Librerías vendor externas sin aislar |
| `web/lib/` | `folder-lib` | Dependencias vendor minificadas | `marked`, `highlight`, etc. | Código propio de aplicación |
| `scripts/` | `folder-scripts` | Utilidades ejecutables fuera del runtime web | `cli/`, `dev/`, `seeders/` | Código importado como librería principal |
| `scripts/seeders/` | `folder-seeders` | Generación y carga de datos sintéticos UNSA | `generar_dataset_unsa.py`, `validar_dataset.py` | Logs o salidas temporales de prueba |
| `test/` | `folder-test` | Suite `pytest` espejando `src/audicode/` | `conftest.py`, `api/`, `consent_engine/`, `core/`, `skills/` | Escrituras mutables fuera de `tmp` |
| `docs/` | `folder-docs` | Documentación viva del proyecto | `README.md`, `api/`, `architecture/`, `guides/`, `history/`, `images/`, `refactor/` | Código fuente ejecutable |
| `archive/` | `folder-archive` | Material histórico conservado sin uso en runtime | `backup/`, `scripts/`, `web/` | Dependencias activas |
| `temp/` | `folder-temp` | Directorio por defecto de runtime/datos locales (ignorado) | `app.db`, `logs/`, `uploads/`, `cache/` | Código fuente versionado |
| `.github/workflows/` | `folder-gh-workflows` | Pipelines de CI/CD GitHub Actions | `ci.yml`, `release.yml` | Secretos |

---

## 2. Vocabulario Compartido entre `audicode` y `GESTITEL`

Ambos repositorios utilizan exactamente el mismo nombre de directorio para cada rol equivalente:
- `routes/`, `database/`, `config/`, `core/`, `resource/`, `scripts/`, `docs/`, `docs/architecture/`, `docs/refactor/`, `test/`, `archive/`.

---

## 3. Excepciones Semánticas Documentadas (`DECISIONES.md#D5`)

Las siguientes carpetas se conservan por claridad de dominio técnico o documental aunque el catálogo estándar de Material Icon Theme no cuente con un icono dedicado exclusivo:
- **`mcp/`**: Servidores e integraciones bajo Model Context Protocol (`src/audicode/mcp/`).
- **`consent_engine/`**: Motor determinista PIMS de auditoría de consentimientos (18 reglas, Audit Gate, verificador).
- **`companion/` y `codex/`**: Integraciones específicas de clientes agénticos.
- **`architecture/`, `guides/`, `refactor/`** *(bajo `docs/`)*: Separación explícita entre arquitectura vigente, guías de uso y trazabilidad de la reestructuración.
