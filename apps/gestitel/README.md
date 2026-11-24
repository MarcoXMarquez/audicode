# GESTITEL — Gestor Integral SGSI & PIMS (UNSA · ISO/IEC 27701:2025)

Plataforma web FastAPI + PostgreSQL para la gestión del Sistema de Gestión de Privacidad de la Información (PIMS / Ley N.° 29733 / ISO/IEC 27701:2025), organizada en arquitectura modular por capas.

---

## Estructura Principal

- `server/`: Aplicación FastAPI (`server/app/{config,core,database,repository,routes,main.py}`), SPA productiva compilada (`server/public/`), plantillas oficiales Excel y dump semilla (`server/resource/`), pruebas automatizadas (`server/test/`) y `Dockerfile`.
- `client/`: Prototipo fuente React/Vite organizado en `src/{components,features,mock,theme}`.
- `database/`: Esquema inicial PostgreSQL (`database/migrations/01_init_gestitel_db.sql`) y semillas SQL (`database/seeders/`).
- `scripts/`: Scripts de carga e inicialización (`populate_db.py`).
- `docs/`: Documentación técnica, diagramas de arquitectura, convenciones de carpetas y trazabilidad de reestructuración.

---

## Inicio Rápido

### 1. Con Docker Compose (PostgreSQL + Backend)

```bash
cp .env.example .env
docker compose up -d --build
# Disponible en http://localhost:8000
```

### 2. Desarrollo Local del Servidor (modo resiliente en memoria o PostgreSQL)

```bash
cd server
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

### 3. Pruebas Automatizadas y Build Frontend

```bash
# Tests de contrato FastAPI y plantillas Excel oficiales
cd server && pytest -q

# Compilación del prototipo cliente (React + Vite)
cd client && npm install && npm run build
```

---

## Arquitectura y Documentación

- [Arquitectura y Diagrama de Capas](docs/architecture/README.md)
- [Convenciones de Carpetas Material Icon Theme](docs/architecture/convenciones.md)
- [Análisis de Paridad Frontend (`server/public/` vs `client/src/`)](docs/architecture/frontend_parity.md)
- [Índice de Documentación](docs/README.md)
- [Bitácora de Reestructuración y Decisiones](docs/refactor/resumen_final.md)
