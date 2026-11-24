@echo off
setlocal enabledelayedexpansion
chcp 65001 >nul

echo ==============================================================================
echo   Ecosistema UNSA PIMS - Detencion Limpia de Servicios
echo   Puertos objetivo: 8000 (GESTITEL) y 7000 (AudiCode Workbench)
echo ==============================================================================
echo.

:: -----------------------------------------------------------------------------
:: Paso 1: Detencion de procesos en puerto 8000 (GESTITEL)
:: -----------------------------------------------------------------------------
echo [1/3] Verificando procesos en puerto 8000 (GESTITEL)...
set FOUND_8000=0
for /f "tokens=5" %%a in ('netstat -ano ^| findstr /r ":8000.*LISTENING"') do (
    set PID_8000=%%a
    if defined PID_8000 (
        echo [INFO] Terminando proceso PID !PID_8000! en puerto 8000...
        taskkill /F /PID !PID_8000! >nul 2>&1
        set FOUND_8000=1
    )
)
if "!FOUND_8000!"=="0" (
    echo [INFO] No se detectaron procesos activos en el puerto 8000.
) else (
    echo [OK] Puerto 8000 liberado.
)

:: -----------------------------------------------------------------------------
:: Paso 2: Detencion de procesos en puerto 7000 (AudiCode Workbench)
:: -----------------------------------------------------------------------------
echo.
echo [2/3] Verificando procesos en puerto 7000 (AudiCode Workbench)...
set FOUND_7000=0
for /f "tokens=5" %%a in ('netstat -ano ^| findstr /r ":7000.*LISTENING"') do (
    set PID_7000=%%a
    if defined PID_7000 (
        echo [INFO] Terminando proceso PID !PID_7000! en puerto 7000...
        taskkill /F /PID !PID_7000! >nul 2>&1
        set FOUND_7000=1
    )
)
if "!FOUND_7000!"=="0" (
    echo [INFO] No se detectaron procesos activos en el puerto 7000.
) else (
    echo [OK] Puerto 7000 liberado.
)

:: -----------------------------------------------------------------------------
:: Paso 3: Verificacion y Finalizacion de Procesos Residuales
:: -----------------------------------------------------------------------------
echo.
echo [3/3] Verificando estado final de sockets...
netstat -ano | findstr /r ":8000.*LISTENING :7000.*LISTENING" >nul 2>&1
if errorlevel 1 (
    echo [OK] Todos los servicios se han detenido correctamente.
) else (
    echo [AVISO] Aun existen procesos escuchando en los puertos.
    echo Desea forzar el cierre de procesos de Python residuales? (S/N)
    set /p RESP="Seleccione [S/N]: "
    if /i "!RESP!"=="S" (
        taskkill /F /IM python.exe >nul 2>&1
        echo [OK] Procesos de Python terminados forzosamente.
    )
)

echo.
echo ==============================================================================
echo   Detencion de servicios completada.
echo ==============================================================================
echo.
pause
