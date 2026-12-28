@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Run setup_windows.bat first.
  pause
  exit /b 1
)
start "ShelfLife API" cmd /k "cd /d ""%~dp0"" && call .venv\Scripts\activate.bat && set SHELFLIFE_CORS_ORIGINS=http://127.0.0.1:5500,http://localhost:5500,https://shelflife-tool.netlify.app && python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000"
timeout /t 2 >nul
start "ShelfLife Frontend" cmd /k "cd /d ""%~dp0"" && py -m http.server 5500 --directory frontend"
timeout /t 2 >nul
start "" http://127.0.0.1:5500
