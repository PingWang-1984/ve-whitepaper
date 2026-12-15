@echo off
rem SPDX-License-Identifier: AGPL-3.0-only
setlocal
cd /d "%~dp0" || exit /b 1
set PYTHONUTF8=1
if not exist ".venv\Scripts\python.exe" python -m venv .venv
if errorlevel 1 goto failure
set "PY=.venv\Scripts\python.exe"
"%PY%" -m pip install --disable-pip-version-check -r tools\requirements.txt
if errorlevel 1 goto failure
"%PY%" tools\sync.py
if errorlevel 1 goto failure
"%PY%" tools\sync.py --check
if errorlevel 1 goto failure
echo Done. Review the updated Markdown files in this folder.
pause
exit /b 0
:failure
echo Update failed. See details above.
pause
exit /b 1
