# ShelfLife

**Inventory intelligence for less waste.** ShelfLife is a student project combining a static web frontend, a FastAPI backend, SQLite inventory storage, and a scikit-learn demand forecasting pipeline. The project has been submitted as part of the PFA course by 2025-AI-397-2025-AI-392-,2025-AI-401,2025-AI-421

## What the machine-learning model does

The model forecasts **next-day SKU sales quantity** from historical sales, promotions, and engineered lag/rolling features. The trained pipeline is a scikit-learn `Pipeline` containing preprocessing (`ColumnTransformer`) and a `RandomForestRegressor`.

The model is evaluated using:
- A chronological 80/20 train/test split, reserving the latest period as the held-out test set.
- `GridSearchCV` with three-fold `TimeSeriesSplit` cross-validation, split by unique day so rows from the same day are not separated across folds.
- MAE, RMSE, and R² on the held-out test set.
- A `joblib` save-and-reload prediction check.

**Scope limitation:** the public benchmark is pasta-focused sales data. It does not contain observed inventory snapshots, expiry outcomes, or food-waste labels. ShelfLife's stock-at-risk score is therefore a transparent heuristic comparing forecast demand with user-entered stock and days to expiry. It is not a model-predicted probability of spoilage.

## Dataset

Download **Hierarchical Sales Data** from [Mendeley Data](https://data.mendeley.com/datasets/njdkntcpc9/1). Extract `hierarchical_sales_data.csv` into:

```text
data/raw/hierarchical_sales_data.csv
```

The CSV is intentionally not bundled in this ZIP. Once added, Git is configured to include this exact dataset file in the repository so Codespaces and other clones can train the model too. Keep the dataset's source attribution and license with the project; the Mendeley record identifies the dataset license as CC BY-NC 3.0.

## Quick start: Windows laptop

1. Install Python 3.11.
2. Extract this project folder.
3. Download and place `hierarchical_sales_data.csv` in `data/raw/`.
4. Double-click `setup_windows.bat` once.
5. Double-click `train_model.bat` and wait for the training report and joblib reload check.
6. Double-click `start_shelflife.bat`.

Open the local app at `http://127.0.0.1:5500`. The API docs are at `http://127.0.0.1:8000/docs`.

If Windows blocks a batch file, right-click it and choose **Run**. The scripts use the project's `.venv` so dependencies are isolated from other Python projects.

## Manual setup (macOS / Linux / terminal)

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r backend/requirements.txt
python backend/scripts/train_model.py
uvicorn backend.app.main:app --reload --host 127.0.0.1 --port 8000
```

In a second terminal:

```bash
python -m http.server 5500 --directory frontend
```

Open `http://127.0.0.1:5500`.

For a quick development-only training run, `python backend/scripts/train_model.py --max-rows 15000` is available. Use the full dataset run for the final evaluation evidence.

## GitHub Codespaces

The `.devcontainer/devcontainer.json` installs dependencies and forwards port 8000. See [CODESPACES.md](CODESPACES.md) for the full setup. Add and commit `data/raw/hierarchical_sales_data.csv` before creating the Codespace, or upload it into that path inside the Codespace.

## Netlify frontend

The `frontend/` directory is a static site. The repository's `netlify.toml` configures Netlify to publish it. See `NETLIFY_SETUP.md` for both the standalone frontend package and API connection options.

Netlify does not host the Python API or execute the scikit-learn model. The backend must run on the same student's computer for local use, or on a separate Python host (Codespaces temporarily, Render later).

## Project structure

```text
shelflife/
├── backend/
│   ├── app/
│   │   ├── api/             # FastAPI routes and request schemas
│   │   ├── core/            # configuration and CORS
│   │   ├── db/              # SQLite database and repository
│   │   └── ml/              # features, pipeline, risk logic, model service
│   ├── scripts/train_model.py
│   └── requirements.txt
├── frontend/                # static Netlify frontend
├── data/raw/                # add hierarchical_sales_data.csv here
├── docs/                    # methodology, notes and viva guide
├── tests/
├── .devcontainer/
├── setup_windows.bat
├── train_model.bat
├── start_shelflife.bat
├── netlify.toml
└── render.yaml              # optional future hosting configuration
```

## Tests

Activate the virtual environment and run:

```bash
pytest -q
```

## Model outputs

A successful full training run creates:

- `backend/app/ml/artifacts/demand_pipeline.joblib`
- `backend/app/ml/artifacts/evaluation.json`

These generated artifacts are ignored by Git by default. Keep the evaluation JSON and training output as submission evidence. The training script reloads the saved model and performs a prediction to verify persistence.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | API and model status |
| GET / POST | `/api/inventory` | List / create inventory |
| PATCH / DELETE | `/api/inventory/{id}` | Update / remove inventory |
| GET | `/api/analytics/summary` | Inventory summary |
| POST | `/api/predictions/forecast` | Next-day demand forecast |
| POST | `/api/predictions/risk` | Forecast + stock-at-risk heuristic |
| GET | `/api/model/report` | Cross-validation and held-out evaluation report |

## Academic submission checklist

- [ ] Student can set up and run the project on their own laptop.
- [ ] Student has made and can explain their own GitHub commits.
- [ ] One scikit-learn Pipeline contains preprocessing and estimator.
- [ ] Cross-validated hyperparameter search has been run.
- [ ] Final metrics are from the held-out chronological test set.
- [ ] Saved model reloads with joblib and performs inference.
- [ ] Dataset source and limitations are acknowledged.

#
