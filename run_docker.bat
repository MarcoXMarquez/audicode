@echo off
chcp 65001 >nul

echo ==============================================================================
echo   Ecosistema UNSA PIMS - Despliegue con Docker Compose (Windows)
echo   GESTITEL (Puerto 8000) ^& AudiCode Workbench (Puerto 7000) ^& PostgreSQL (5433)
echo ==============================================================================
echo.

cd /d "%~dp0"

echo [1/3] Levantando contenedores en segundo plano...
docker compose up -d --build

echo.
echo [2/3] Esperando 5 segundos para que los servicios esten saludables...
timeout /t 5 /nobreak >nul

echo [3/3] Abriendo aplicaciones en el navegador...
start http://localhost:8000
start http://localhost:7000

echo.
echo ==============================================================================
echo   Ecosistema Docker Activo:
echo   - GESTITEL: http://localhost:8000
echo   - AudiCode: http://localhost:7000
echo   - PostgreSQL: localhost:5433 (BD: gestitel_db, User: gestitel)
echo.
echo   Para ver logs: docker compose logs -f
echo   Para detener:  docker compose down
echo ==============================================================================
pause
