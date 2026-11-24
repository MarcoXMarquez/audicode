# Ecosistema UNSA PIMS — GESTITEL & AudiCode Workbench

Sistema Integrado de Gestion de Privacidad de la Informacion (PIMS) y Auditoria Forense Automatizada para el Entorno Universitario de la Universidad Nacional de San Agustin de Arequipa (UNSA).

---

## 1. Marco Normativo y de Cumplimiento

El ecosistema implementa controles de proteccion y gobernanza alineados con:

* **Ley N.° 29733**: Ley de Proteccion de Datos Personales de la Republica del Peru y su Reglamento (D.S. 003-2013-JUS).
* **ISO/IEC 27701:2025**: Sistemas de Gestion de la Informacion de Privacidad (PIMS) — Requisitos y directrices para responsables y encargados del tratamiento.
* **ISO/IEC 27001:2022**: Sistema de Gestion de Seguridad de la Informacion (SGSI).

---

## 2. Equipo de Desarrollo

| N.° | Integrante | Rol en el Proyecto |
| :---: | :--- | :--- |
| 1 | Alfonso Huacasi Sebastian Alejandro | Arquitectura de Datos y Motor Forense |
| 2 | Marquez Herrera Marco Antonio | Coordinacion General, Backend e Integracion de Sistemas |
| 3 | Huisa Perez Willy Alexander | Desarrollo Frontend y Experiencia de Usuario (UI/UX) |
| 4 | Ayamamani Añasco Francis Willian | Infraestructura, Seguridad y Pruebas de Calidad |

---

## 3. Arquitectura del Ecosistema

El ecosistema esta estructurado bajo un modelo de monorepo con arquitectura de microservicios desacoplados que convergen en una base de datos relacional comun.

```mermaid
flowchart TD
    subgraph CLIENTES[Navegador Web / Interfaz de Usuario]
        UI_G["GESTITEL UI (Puerto :8000)"]
        UI_A["AudiCode Workbench UI (Puerto :7000)"]
    end

    subgraph SERVICIOS[Servicios de Backend]
        API_G["GESTITEL Server (FastAPI / Uvicorn :8000)"]
        API_A["AudiCode Engine (FastAPI / Uvicorn :7000)"]
    end

    subgraph PERSISTENCIA[Capa de Persistencia Unificada]
        PG[("PostgreSQL 16 (:5433)\nDB: gestitel_db\nSchema: demo.core_consent")]
        SQLITE[("SQLite Sincronizado Local\nFallback de Resiliencia")]
    end

    UI_G <--> API_G
    UI_A <--> API_A

    UI_G -. "Deep Link (?consent=, ?view=)" .-> UI_A
    UI_A -. "Deep Link (?tab=consents, ?tab=docs)" .-> UI_G

    API_G --> PG
    API_A --> PG
    API_A -. "Modo Desconectado" .-> SQLITE
```

### Componentes Principales

1. **GESTITEL (Puerto 8000):**
   * Plataforma operativa del responsable del tratamiento (Controller PIMS).
   * Gestion integral del ciclo de vida del consentimiento digital universitario.
   * Registro y catalogacion de macroprocesos (`PROC-UNSA-01` a `PROC-UNSA-06`), documentos normativos, politicas de privacidad y acuerdos DPA.
   * Modulo de gestion de incidentes de seguridad y notificaciones a titulares.
   * Asistente conversacional de soporte a la gestion.

2. **AudiCode Workbench (Puerto 7000):**
   * Estacion de trabajo para auditores internos y oficiales de proteccion de datos (DPO).
   * Motor forense deterministico con 18 reglas de evaluacion automatica de cumplimiento normativo.
   * Mecanismo *Audit-on-Write* para verificacion en tiempo real de sellos criptograficos y hashes SHA-256 de consentimientos.
   * Visor comparativo de clausulas contractuales y acuerdos de transferencia internacional de datos.
   * Modulo de evaluacion de necesidad de tratamiento segun base legal (Consentimiento obligatorio vs. exencion por interes legitimo / cumplimiento legal).

3. **PostgreSQL (Puerto 5433):**
   * Instancia relacional unificada (`gestitel_db`), tabla maestra en esquema `demo.core_consent`.
   * Garantiza la coherencia transaccional entre las operaciones de captura en GESTITEL y el analisis forense en AudiCode.

---

## 4. Protocolo de Navegacion Bidireccional (Deep Linking)

Ambas plataformas implementan un contrato de navegacion cruzada mediante parametros URL estandarizados, permitiendo transitar entre la vista operativa y el dictamen de auditoria sin perdida de contexto.

### 4.1 De GESTITEL (:8000) a AudiCode (:7000)

| Accion en GESTITEL | URL Destino en AudiCode | Descripcion |
| :--- | :--- | :--- |
| Clic en boton de escudo en tabla de consentimientos | `http://localhost:7000/?consent=CONS-2026-UNSA-001` | Abre la Bandeja de Hallazgos y selecciona el expediente con sus reglas incumplidas y hash SHA-256. |
| Auditar instrumento normativo en modulo Documentos | `http://localhost:7000/?view=documents&doc=POL-UNSA-BIEN-v2.0` | Abre el Visor Comparativo de Documentos posicionando la politica seleccionada. |
| Auditar legalidad de macroproceso universitario | `http://localhost:7000/?view=processes&proc=PROC-UNSA-02` | Abre la matriz de Determinacion de Procesos (SI/NO) y resalta el proceso consultado. |
| Consultar cumplimiento global PIMS | `http://localhost:7000/?view=compliance` | Despliega el Dashboard de Cumplimiento ISO/IEC 27701 y Ley 29733. |
| Clic en Sidebar inferior | `http://localhost:7000/` | Enlace permanente al Workbench forense de AudiCode. |

### 4.2 De AudiCode (:7000) a GESTITEL (:8000)

| Accion en AudiCode | URL Destino en GESTITEL | Descripcion |
| :--- | :--- | :--- |
| Clic en "Ver expediente en GESTITEL" (Columnas B/C) | `http://localhost:8000/?tab=consents&id=CONS-2026-UNSA-001` | Posiciona la interfaz en la pestaña Consentimientos y resalta la fila del registro. |
| Clic en "Abrir ficha en GESTITEL" en Visor de Documentos | `http://localhost:8000/?tab=documents&doc=POL-UNSA-BIEN-v2.0` | Posiciona la interfaz en el modulo de Documentos Normativos. |
| Clic en "Ver inventario de activos" en Vista Procesos | `http://localhost:8000/?tab=processes&proc=PROC-UNSA-02` | Abre la vista de macroprocesos para examinar activos y bases de datos vinculadas. |
| Clic en Sidebar inferior | `http://localhost:8000/` | Enlace permanente a la consola operativa de GESTITEL. |

---

## 5. Guia de Inicio Rapido

### 5.1 En Entornos Windows (10 / 11)

#### Paso 1: Instalacion automatizada
Abra una consola de comandos (`cmd`) en la raiz del proyecto y ejecute:
```cmd
install_windows.bat
```
El script realizara las siguientes tareas de forma automatica:
1. Validara la presencia de Python 3 en el `PATH`.
2. Creara los entornos virtuales aislados en `apps/gestitel/.venv` y `apps/audicode/.venv`.
3. Instalara las dependencias requeridas desde `requirements.txt`.
4. Configurara los archivos de variables de entorno `.env`.
5. Si Docker esta presente, iniciara la base de datos PostgreSQL en el puerto `5433`.

#### Paso 2: Lanzamiento del ecosistema
Ejecute el lanzador desatendido:
```cmd
run_windows.bat
```
O mediante PowerShell:
```powershell
.\run_windows.ps1
```
El script iniciara los dos servidores en segundo plano y abrira automaticamente ambas interfaces en su navegador predeterminado.

#### Paso 3: Detencion segura
Para detener los servicios en cualquier momento:
```cmd
stop_windows.bat
```

---

### 5.2 En Entornos Linux / macOS

#### Opcion A: Ejecucion Nativa con Scripts Shell
Otorgue permisos de ejecucion y lance los servicios:
```bash
chmod +x run_linux.sh
./run_linux.sh
```

#### Opcion B: Orquestacion Completa con Docker Compose
```bash
docker compose up -d
```
Para detener los contenedores:
```bash
docker compose down
```

---

## 6. Estructura de Directorios del Monorepo

El repositorio sigue una nomenclatura unificada en minúsculas (`kebab-case`) alineada con **Material Icon Theme (PKief)**:

```text
.
├── .github/workflows/             # Pipelines de CI/CD unificados (GESTITEL & AudiCode)
├── .gitignore                     # Reglas de exclusion unificadas (Python, Node, Docker, secretos, runtime)
├── README.md                      # Documentacion maestra de arquitectura y despliegue
├── docker-compose.yml             # Orquestacion unificada (PostgreSQL + GESTITEL + AudiCode)
├── install_windows.bat            # Instalador desatendido para Windows (Python, venv, deps)
├── run_docker.bat                 # Lanzador rapido con Docker Compose en Windows
├── run_linux.sh                   # Lanzador nativo para entornos Linux / macOS
├── run_windows.bat                # Lanzador concurrente para Windows (puertos 8000 y 7000)
├── run_windows.ps1                # Lanzador PowerShell enriquecido con manejo de excepciones
├── stop_windows.bat               # Script de detencion limpia de sockets y procesos
├── apps/                          # Servicios y aplicaciones del ecosistema
│   ├── audicode/                  # AudiCode Workbench Forense (Puerto :7000)
│   │   ├── src/audicode/          # Paquete FastAPI, motor de 18 reglas, RAG y agentes
│   │   ├── skills/                # Skills deterministicas ISO/IEC 27701:2025
│   │   ├── web/                   # Frontend estatico y visor comparativo
│   │   ├── test/                  # Suite automatizada pytest
│   │   └── docs/                  # Documentacion interna y convenciones de AudiCode
│   └── gestitel/                  # Plataforma Operativa GESTITEL (Puerto :8000)
│       ├── server/                # Backend FastAPI modular, SPA compilada y tests
│       ├── client/                # Codigo fuente frontend React + Vite
│       ├── database/              # Migraciones SQL iniciales y seeders PostgreSQL
│       └── docs/                  # Documentacion interna y convenciones de GESTITEL
├── assets/                        # Diagramas de arquitectura e imagenes institucionales
├── docs/                          # Documentacion tecnica, entregables y normativa UNSA
│   ├── README.md                  # Indice general de documentacion
│   ├── architecture/              # Ingenieria inversa, modelo de datos y blueprints PIMS
│   ├── deliverables/              # Entregables formales (DOCX y PDF)
│   ├── guides/                    # Guias de pruebas y exposicion
│   ├── pims-unsa/                 # Plantillas PIMS UNSA, dataset sintetico y guia de integracion
│   ├── templates/                 # Plantillas base ISO/IEC 27001:2013 e ISO/IEC 27701:2025
│   └── unsa-transparency/         # Instrumentos oficiales UNSA (ROF, TUPA, PEI, FUT, Politicas)
└── scripts/                       # Scripts generadores de diagramas y entregables
```

### Documentación Clave

- [Índice de Documentación del Monorepo](docs/README.md)
- [Documentación de GESTITEL](apps/gestitel/README.md)
- [Documentación de AudiCode Workbench](apps/audicode/README.md)
- [Guía de Integración UNSA PIMS](docs/pims-unsa/README_INTEGRACION_AUDICODE_GESTITEL.md)

---

## 7. Verificacion de Puertos y Servicios

| Servicio | Puerto Local | Endpoint de Verificacion | Protocolo |
| :--- | :---: | :--- | :---: |
| GESTITEL Operativo | `8000` | `http://localhost:8000/api/health` | HTTP / JSON |
| AudiCode Workbench | `7000` | `http://localhost:7000/api/v1/health` | HTTP / JSON |
| PostgreSQL Unificado | `5433` | `localhost:5433 (gestitel_db)` | TCP / PostgreSQL |
