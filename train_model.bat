@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Run setup_windows.bat first.
  pause
  exit /b 1
)
if not exist "data\raw\hierarchical_sales_data.csv" (
  echo Dataset missing: data\raw\hierarchical_sales_data.csv
  echo Download it from https://data.mendeley.com/datasets/njdkntcpc9/1
  pause
  exit /b 1
)
call ".venv\Scripts\activate.bat"
python backend\scripts\train_model.py
if errorlevel 1 (
  echo Model training failed. Review the error above.
  pause
  exit /b 1
)
pause
