@echo off
cd /d "%~dp0.."
if exist "venv\Scripts\pythonw.exe" (
    start "" "venv\Scripts\pythonw.exe" "desktop\audicode_desktop.py"
) else (
    start "" pythonw "desktop\audicode_desktop.py"
)
