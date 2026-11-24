@echo off
chcp 65001 >nul

echo ==============================================================================
echo   Ecosistema UNSA PIMS - Lanzador Multiplataforma Windows
echo   GESTITEL (Puerto 8000) ^& AudiCode Workbench (Puerto 7000)
echo   Normativa: Ley N.° 29733 ^& ISO/IEC 27701:2025
echo ==============================================================================
echo.

cd /d "%~dp0"

:: -----------------------------------------------------------------------------
:: Paso 0: Levantar contenedor PostgreSQL si Docker está disponible
:: -----------------------------------------------------------------------------
docker info >nul 2>&1
if not errorlevel 1 (
    echo [0/3] Iniciando base de datos PostgreSQL en contenedor Docker (puerto 5433)...
    docker compose up -d postgres >nul 2>&1
    echo [OK] Contenedor gestitel-postgres activo.
) else (
    echo [INFO] Docker no detectado o daemon inactivo; se utilizara persistencia integrada.
)
echo.

echo [1/3] Iniciando servidor operativo GESTITEL en puerto 8000...
start "GESTITEL Server (:8000)" /min cmd /k "cd apps\gestitel\server && set PORT=8000 && call ..\.venv\Scripts\activate && python -m uvicorn app.main:app --host 0.0.0.0 --port 8000"

echo [2/3] Iniciando auditoria forense AudiCode Workbench en puerto 7000...
start "AudiCode Workbench (:7000)" /min cmd /k "cd apps\audicode && set PYTHONPATH=src && set AUTH_ENABLED=false && set APP_PORT=7000 && call .venv\Scripts\activate && python -m uvicorn audicode.app:app --host 0.0.0.0 --port 7000"

echo [3/3] Esperando 3 segundos a la estabilizacion de puertos...
timeout /t 3 /nobreak >nul

echo [INFO] Abriendo aplicaciones en el navegador predeterminado...
start http://localhost:8000
start http://localhost:7000

echo.
echo ==============================================================================
echo   Ecosistema UNSA PIMS Operativo con Exito
echo ==============================================================================
echo   - GESTITEL (Operativo PIMS):          http://localhost:8000
echo   - AudiCode Workbench (Auditoria):     http://localhost:7000
echo.
echo   Para detener ambos servidores de forma ordenada, ejecute: stop_windows.bat
echo ==============================================================================
echo.
pause
