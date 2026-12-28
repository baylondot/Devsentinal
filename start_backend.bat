@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Run setup_windows.bat first.
  pause
  exit /b 1
)
call ".venv\Scripts\activate.bat"
set SHELFLIFE_CORS_ORIGINS=http://127.0.0.1:5500,http://localhost:5500,https://shelflife-tool.netlify.app
python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000
