# Local setup guide (Windows)

## Before starting

Install Python 3.11 from https://www.python.org/downloads/. During installation, enable **Add Python to PATH**.

Download the Hierarchical Sales Data CSV from https://data.mendeley.com/datasets/njdkntcpc9/1, extract `hierarchical_sales_data.csv`, and put it here:

`data/raw/hierarchical_sales_data.csv`

## First-time setup

Double-click `setup_windows.bat`. It creates a project-local `.venv` and installs all Python packages.

## Train the model

Double-click `train_model.bat`. The full training run performs chronological cross-validation, evaluates the final model on the held-out test period, saves the pipeline and report, and checks that the saved pipeline reloads.

Do not use development-only `--max-rows` settings for the final submitted evaluation.

## Start the application

Double-click `start_shelflife.bat`. It opens separate terminal windows for the FastAPI backend and frontend server, then opens the app.

- Frontend: http://127.0.0.1:5500
- API health: http://127.0.0.1:8000/api/health
- Interactive API documentation: http://127.0.0.1:8000/docs

Keep both terminal windows open while using the app. Close them to stop the application.

## Troubleshooting

- **Python not found:** install Python 3.11 and enable PATH integration.
- **Dataset missing:** check the exact filename and folder path.
- **Model not ready:** run `train_model.bat` successfully before starting the app.
- **Port already in use:** close the other process using port 8000 or 5500, then retry.
- **PowerShell activation policy:** the batch files use `activate.bat` and do not require PowerShell activation.

The database is a local SQLite file named `shelflife.db` in the project root. Back it up if you need to preserve entered inventory.
