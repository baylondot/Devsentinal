@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  echo Python launcher not found. Install Python 3.11.
  pause
  exit /b 1
)
start "" http://127.0.0.1:5500
py -m http.server 5500 --directory frontend
