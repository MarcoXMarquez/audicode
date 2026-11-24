@echo off
setlocal enabledelayedexpansion
chcp 65001 >nul

echo ==============================================================================
echo   Ecosistema UNSA PIMS - Instalador Desatendido para Windows
echo   GESTITEL (Puerto 8000) ^& AudiCode Workbench (Puerto 7000)
echo   Normativa: Ley N.° 29733 ^& ISO/IEC 27701:2025
echo ==============================================================================
echo.

cd /d "%~dp0"

:: -----------------------------------------------------------------------------
:: Paso 1: Verificacion de Python 3 en PATH
:: -----------------------------------------------------------------------------
echo [1/5] Verificando instalacion de Python en PATH del sistema...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] No se detecto el comando 'python' en el PATH del sistema.
    echo Asegurese de tener instalado Python 3.10 o superior (https://www.python.org/)
    echo y haber marcado la opcion "Add Python to PATH" durante la instalacion.
    echo.
    pause
    exit /b 1
)

for /f "tokens=2" %%v in ('python --version 2^>^&1') do set PYTHON_VERSION=%%v
echo [OK] Python detectado: version %PYTHON_VERSION%

for /f "tokens=1 delims=." %%a in ("%PYTHON_VERSION%") do set MAJOR_VER=%%a
if not "%MAJOR_VER%"=="3" (
    echo [ERROR] Se requiere Python 3. Version detectada: %PYTHON_VERSION%
    echo Por favor actualice a Python 3.10 o superior.
    pause
    exit /b 1
)

:: -----------------------------------------------------------------------------
:: Paso 2: Creacion de Entornos Virtuales
:: -----------------------------------------------------------------------------
echo.
echo [2/5] Verificando y configurando entornos virtuales...

:: GESTITEL
if not exist "apps\gestitel\.venv" (
    echo [INFO] Creando entorno virtual en apps\gestitel\.venv...
    python -m venv apps\gestitel\.venv
    if errorlevel 1 (
        echo [ERROR] No fue posible crear el entorno virtual en apps\gestitel\.venv.
        pause
        exit /b 1
    )
    echo [OK] Entorno virtual apps\gestitel\.venv creado exitosamente.
) else (
    echo [OK] Entorno virtual apps\gestitel\.venv ya existente.
)

:: AudiCode
if not exist "apps\audicode\.venv" (
    echo [INFO] Creando entorno virtual en apps\audicode\.venv...
    python -m venv apps\audicode\.venv
    if errorlevel 1 (
        echo [ERROR] No fue posible crear el entorno virtual en apps\audicode\.venv.
        pause
        exit /b 1
    )
    echo [OK] Entorno virtual apps\audicode\.venv creado exitosamente.
) else (
    echo [OK] Entorno virtual apps\audicode\.venv ya existente.
)

:: -----------------------------------------------------------------------------
:: Paso 3: Instalacion de Dependencias
:: -----------------------------------------------------------------------------
echo.
echo [3/5] Instalando paquetes y librerias requeridas (pip)...

if exist "apps\gestitel\server\requirements.txt" (
    echo [INFO] Instalando dependencias de GESTITEL (FastAPI, psycopg2, uvicorn)...
    call apps\gestitel\.venv\Scripts\activate.bat
    python -m pip install --upgrade pip --quiet
    pip install -r apps\gestitel\server\requirements.txt --quiet
    call deactivate
    echo [OK] Dependencias de GESTITEL instaladas.
) else (
    echo [AVISO] No se encontro apps\gestitel\server\requirements.txt.
)

if exist "apps\audicode\requirements.txt" (
    echo [INFO] Instalando dependencias de AudiCode (FastAPI, SQLAlchemy, crypto)...
    call apps\audicode\.venv\Scripts\activate.bat
    python -m pip install --upgrade pip --quiet
    pip install -r apps\audicode\requirements.txt --quiet
    call deactivate
    echo [OK] Dependencias de AudiCode instaladas.
) else (
    echo [AVISO] No se encontro apps\audicode\requirements.txt.
)

:: -----------------------------------------------------------------------------
:: Paso 4: Variables de Entorno (.env)
:: -----------------------------------------------------------------------------
echo.
echo [4/5] Comprobando configuracion de variables de entorno (.env)...

if exist "apps\audicode\.env.example" (
    if not exist "apps\audicode\.env" (
        echo [INFO] Copiando apps\audicode\.env.example a apps\audicode\.env...
        copy "apps\audicode\.env.example" "apps\audicode\.env" >nul
        echo [OK] apps\audicode\.env creado.
    ) else (
        echo [OK] apps\audicode\.env ya se encuentra configurado.
    )
)

if exist "apps\gestitel\.env.example" (
    if not exist "apps\gestitel\.env" (
        echo [INFO] Copiando apps\gestitel\.env.example a apps\gestitel\.env...
        copy "apps\gestitel\.env.example" "apps\gestitel\.env" >nul
        echo [OK] apps\gestitel\.env creado.
    ) else (
        echo [OK] apps\gestitel\.env ya se encuentra configurado.
    )
)

:: -----------------------------------------------------------------------------
:: Paso 5: Verificacion y Despliegue de Docker (PostgreSQL)
:: -----------------------------------------------------------------------------
echo.
echo [5/5] Comprobando disponibilidad de Docker para PostgreSQL...

docker --version >nul 2>&1
if not errorlevel 1 (
    docker info >nul 2>&1
    if not errorlevel 1 (
        echo [INFO] Motor Docker detectado y activo.
        echo [INFO] Iniciando servicio de base de datos PostgreSQL en puerto 5433...
        if exist "docker-compose.yml" (
            docker compose up -d postgres
        ) else if exist "apps\gestitel\docker-compose.yml" (
            docker compose -f apps\gestitel\docker-compose.yml up -d db
        )
        echo [OK] Contenedor PostgreSQL iniciado correctamente.
    ) else (
        echo [AVISO] Docker Desktop instalado pero el daemon no esta iniciado.
        echo [INFO] El sistema operara con persistencia SQLite fallback hasta que inicie Docker.
    )
) else (
    echo [INFO] Docker no detectado en el sistema.
    echo [INFO] Modo local SQLite habilitado de forma predeterminada.
)

echo.
echo ==============================================================================
echo   Instalacion Completada con Exito
echo ==============================================================================
echo   El ecosistema se encuentra listo para su ejecucion.
echo   Para iniciar ambos servidores (GESTITEL :8000 y AudiCode :7000), ejecute:
echo.
echo       run_windows.bat
echo.
echo   o en PowerShell:
echo.
echo       .\run_windows.ps1
echo ==============================================================================
echo.
pause
