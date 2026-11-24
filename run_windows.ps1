# Ecosistema UNSA PIMS - Lanzador Multiplataforma PowerShell
# GESTITEL (Puerto 8000) & AudiCode Workbench (Puerto 7000)
# Normativa: Ley N. 29733 (Peru) & ISO/IEC 27701:2025

[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

Write-Host "==============================================================================" -ForegroundColor Cyan
Write-Host "  Ecosistema UNSA PIMS - Lanzador PowerShell (Windows 10/11)" -ForegroundColor Cyan
Write-Host "  GESTITEL (:8000) & AudiCode Workbench (:7000)" -ForegroundColor Cyan
Write-Host "==============================================================================" -ForegroundColor Cyan
Write-Host ""

$RootPath = Split-Path -Parent $MyInvocation.MyCommand.Definition
if (-not $RootPath) { $RootPath = Get-Location }

try {
    # Validacion y resolucion de binarios de Python
    $GestitelVenvPython = Join-Path $RootPath "apps\gestitel\.venv\Scripts\python.exe"
    $AudiCodeVenvPython = Join-Path $RootPath "apps\audicode\.venv\Scripts\python.exe"

    if (Test-Path $GestitelVenvPython) {
        $GestitelCmd = $GestitelVenvPython
        Write-Host "[OK] Entorno virtual detectado para GESTITEL: apps\gestitel\.venv" -ForegroundColor Green
    } else {
        $GestitelCmd = "python"
        Write-Host "[AVISO] Entorno virtual no encontrado en apps\gestitel\.venv. Utilizando python global." -ForegroundColor Yellow
    }

    if (Test-Path $AudiCodeVenvPython) {
        $AudiCodeCmd = $AudiCodeVenvPython
        Write-Host "[OK] Entorno virtual detectado para AudiCode: apps\audicode\.venv" -ForegroundColor Green
    } else {
        $AudiCodeCmd = "python"
        Write-Host "[AVISO] Entorno virtual no encontrado en apps\audicode\.venv. Utilizando python global." -ForegroundColor Yellow
    }

    # 1. Iniciar GESTITEL Server (Puerto 8000)
    Write-Host ""
    Write-Host "[1/3] Iniciando GESTITEL Server en http://localhost:8000..." -ForegroundColor Cyan
    $GestitelDir = Join-Path $RootPath "apps\gestitel\server"
    $GestitelProcess = Start-Process -FilePath $GestitelCmd -ArgumentList "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000" -WorkingDirectory $GestitelDir -WindowStyle Minimized -PassThru

    Write-Host "      Proceso GESTITEL iniciado con PID: $($GestitelProcess.Id)" -ForegroundColor DarkGray

    # 2. Iniciar AudiCode Workbench (Puerto 7000)
    Write-Host "[2/3] Iniciando AudiCode Workbench en http://localhost:7000..." -ForegroundColor Cyan
    $AudiCodeDir = Join-Path $RootPath "apps\audicode"
    $env:PYTHONPATH = Join-Path $AudiCodeDir "src"
$AudiCodeProcess = Start-Process -FilePath $AudiCodeCmd -ArgumentList "-m", "uvicorn", "audicode.app:app", "--host", "0.0.0.0", "--port", "7000" -WorkingDirectory $AudiCodeDir -WindowStyle Minimized -PassThru

    Write-Host "      Proceso AudiCode iniciado con PID: $($AudiCodeProcess.Id)" -ForegroundColor DarkGray

    # 3. Esperar estabilizacion de puertos de red
    Write-Host "[3/3] Esperando 3 segundos a la estabilizacion de sockets de red..." -ForegroundColor Cyan
    Start-Sleep -Seconds 3

    # Abrir URLs en el navegador predeterminado
    Write-Host "[INFO] Abriendo aplicaciones en el navegador predeterminado..." -ForegroundColor Green
    Start-Process "http://localhost:8000"
    Start-Process "http://localhost:7000"

    Write-Host ""
    Write-Host "==============================================================================" -ForegroundColor Green
    Write-Host "  Ecosistema UNSA PIMS Operativo con Exito" -ForegroundColor Green
    Write-Host "==============================================================================" -ForegroundColor Green
    Write-Host "  - GESTITEL Operativo:              http://localhost:8000 (PID: $($GestitelProcess.Id))" -ForegroundColor White
    Write-Host "  - AudiCode Workbench Forense:      http://localhost:7000 (PID: $($AudiCodeProcess.Id))" -ForegroundColor White
    Write-Host ""
    Write-Host "  Para detener los servicios ejecute: .\stop_windows.bat" -ForegroundColor Yellow
    Write-Host "  O termine los procesos con: Stop-Process -Id $($GestitelProcess.Id), $($AudiCodeProcess.Id)" -ForegroundColor Yellow
    Write-Host "==============================================================================" -ForegroundColor Green
}
catch {
    Write-Host ""
    Write-Host "[ERROR] Ocurrio un error critico al iniciar los servicios:" -ForegroundColor Red
    Write-Host $_.Exception.Message -ForegroundColor Red
    Write-Host ""
}
