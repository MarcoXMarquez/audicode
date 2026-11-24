#!/usr/bin/env bash
set -euo pipefail

# ==============================================================================
# Ecosistema UNSA PIMS - Lanzador Local Linux
# GESTITEL (Puerto 8000) & AudiCode Workbench (Puerto 7000)
# Normativa: Ley N.° 29733 & ISO/IEC 27701:2025
# ==============================================================================

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR"

echo "=============================================================================="
echo "  Ecosistema UNSA PIMS - Lanzador Local Linux"
echo "  GESTITEL (:8000) & AudiCode Workbench (:7000)"
echo "=============================================================================="
echo ""

# 1. Comprobacion de Docker para PostgreSQL
if command -v docker >/dev/null 2>&1 && docker info >/dev/null 2>&1; then
    echo "[INFO] Motor Docker detectado. Asegurando base de datos PostgreSQL (:5433)..."
    if [ -f "docker-compose.yml" ]; then
        docker compose up -d postgres 2>/dev/null || true
    elif [ -f "apps/gestitel/docker-compose.yml" ]; then
        docker compose -f apps/gestitel/docker-compose.yml up -d db 2>/dev/null || true
    fi
else
    echo "[AVISO] Docker no disponible o inactivo. Los servicios utilizaran SQLite fallback."
fi

# 2. Iniciar GESTITEL en segundo plano
echo "[1/2] Iniciando GESTITEL Server en http://localhost:8000..."
(
    cd "$ROOT_DIR/apps/gestitel/server"
    if [ -d "../.venv" ]; then
        # shellcheck disable=SC1091
        source ../.venv/bin/activate
    elif [ -d ".venv" ]; then
        # shellcheck disable=SC1091
        source .venv/bin/activate
    fi
    python3 -m uvicorn app.main:app --host 0.0.0.0 --port 8000
) &
PID_GEST=$!

# 3. Iniciar AudiCode en segundo plano
echo "[2/2] Iniciando AudiCode Workbench en http://localhost:7000..."
(
    cd "$ROOT_DIR/apps/audicode"
    if [ -d ".venv" ]; then
        # shellcheck disable=SC1091
        source .venv/bin/activate
    fi
    PYTHONPATH=src python3 -m uvicorn audicode.app:app --host 0.0.0.0 --port 7000
) &
PID_AUDI=$!

cleanup() {
    echo ""
    echo "[INFO] Deteniendo servicios GESTITEL (PID $PID_GEST) y AudiCode (PID $PID_AUDI)..."
    kill -TERM "$PID_GEST" "$PID_AUDI" 2>/dev/null || true
    wait "$PID_GEST" 2>/dev/null || true
    wait "$PID_AUDI" 2>/dev/null || true
    echo "[OK] Servicios detenidos correctamente."
    exit 0
}

trap cleanup SIGINT SIGTERM

echo ""
echo "=============================================================================="
echo "  Ecosistema UNSA PIMS Operativo en Linux"
echo "=============================================================================="
echo "  - GESTITEL Operativo:              http://localhost:8000 (PID $PID_GEST)"
echo "  - AudiCode Workbench:              http://localhost:7000 (PID $PID_AUDI)"
echo ""
echo "  Presione Ctrl+C en esta consola para detener ambos servicios."
echo "=============================================================================="
echo ""

wait
