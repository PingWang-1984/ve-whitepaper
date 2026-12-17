@echo off
setlocal
cd /d "%~dp0"
where pythonw.exe >nul 2>&1
if not errorlevel 1 (
    start "" pythonw.exe -B "%~dp0app.py"
    exit /b
)
py -3 -B app.py
if errorlevel 1 pause
