@echo off
setlocal
cd /d "%~dp0"
for %%V in (3.14 3.13 3.12 3.11) do (
  py -%%V -c "import sys,platform;sys.exit(sys.maxsize < 2**32 or platform.machine().lower() not in ('amd64','x86_64'))" >nul 2>nul
  if not errorlevel 1 (
    py -%%V launch_windows.py
    if errorlevel 1 pause
    exit /b
  )
)
python launch_windows.py
if errorlevel 1 pause
