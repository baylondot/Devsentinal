import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import GridSearchCV, TimeSeriesSplit

from backend.app.ml.features import FEATURES, make_supervised, to_long_sales
from backend.app.ml.pipeline import build_pipeline

DEFAULT_DATA_PATH = ROOT / "data" / "raw" / "hierarchical_sales_data.csv"


def load_dataset(data_path: Path) -> pd.DataFrame:
    """Load the original hierarchical sales CSV from the project data folder."""
    if not data_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {data_path}\\n\\n"
            "Download the Hierarchical Sales Data from "
            "https://data.mendeley.com/datasets/njdkntcpc9/1\\n"
            "Extract hierarchical_sales_data.csv into data/raw/."
        )

    print(f"Loading dataset: {data_path}")
    frame = pd.read_csv(data_path)
    if frame.empty:
        raise RuntimeError("The dataset CSV is empty.")
    print(f"Loaded {len(frame):,} source rows and {len(frame.columns)} columns.")
    return frame


def main():
    parser = argparse.ArgumentParser(
        description="Train and evaluate the ShelfLife next-day demand model."
    )
    parser.add_argument("--max-rows", type=int, default=0,
                        help="Optional maximum number of engineered rows (0 = all rows).")
    parser.add_argument("--data-path", type=Path, default=DEFAULT_DATA_PATH,
                        help="Path to hierarchical_sales_data.csv.")
    args = parser.parse_args()

    frame = load_dataset(args.data_path)
    long_data = to_long_sales(frame)
    data = (
        make_supervised(long_data)
        .sort_values("day_index")
        .reset_index(drop=True)
    )

    if data.empty:
        raise RuntimeError("Feature engineering produced no training rows.")
    if args.max_rows and len(data) > args.max_rows:
        data = data.tail(args.max_rows).reset_index(drop=True)

    days = np.array(sorted(data.day_index.unique()))
    if len(days) < 30:
        raise RuntimeError("Not enough chronological days after feature engineering.")

    cutoff = days[int(len(days) * 0.8)]
    train = data[data.day_index < cutoff].copy()
    test = data[data.day_index >= cutoff].copy()
    if train.empty or test.empty:
        raise RuntimeError("Chronological train/test split produced an empty partition.")

    X_train, y_train = train[FEATURES], train["target"]
    X_test, y_test = test[FEATURES], test["target"]

    # Split unique days first so rows from one day never cross CV partitions.
    unique_train_days = np.array(sorted(train.day_index.unique()))
    if len(unique_train_days) < 4:
        raise RuntimeError("Not enough training days for three-fold time-series CV.")

    splitter = TimeSeriesSplit(n_splits=3)
    train_day_values = train.day_index.to_numpy()
    cv_splits = []
    for fit_idx, valid_idx in splitter.split(unique_train_days):
        fit_days = unique_train_days[fit_idx]
        valid_days = unique_train_days[valid_idx]
        fit_rows = np.flatnonzero(np.isin(train_day_values, fit_days))
        valid_rows = np.flatnonzero(np.isin(train_day_values, valid_days))
        cv_splits.append((fit_rows, valid_rows))

    search = GridSearchCV(
        estimator=build_pipeline(),
        param_grid={
            "model__n_estimators": [100, 160],
            "model__max_depth": [None, 12],
            "model__min_samples_leaf": [1, 3],
        },
        scoring="neg_mean_absolute_error",
        cv=cv_splits,
        # Avoid nested parallelism: the Random Forest itself uses available cores.
        n_jobs=1,
        refit=True,
        verbose=2,
    )

    print(f"Training rows: {len(train):,}; held-out rows: {len(test):,}")
    print("Fitting 3 chronological folds for each of 8 parameter combinations.")
    search.fit(X_train, y_train)

    prediction = np.maximum(search.best_estimator_.predict(X_test), 0)
    report = {
        "dataset": "Hierarchical Sales Data",
        "dataset_url": "https://data.mendeley.com/datasets/njdkntcpc9/1",
        "target": "next-day SKU sales quantity",
        "rows": int(len(data)),
        "train_rows": int(len(train)),
        "test_rows": int(len(test)),
        "cv": "TimeSeriesSplit(n_splits=3), split by unique day",
        "best_params": search.best_params_,
        "best_cv_mae": float(-search.best_score_),
        "held_out_test": {
            "mae": float(mean_absolute_error(y_test, prediction)),
            "rmse": float(mean_squared_error(y_test, prediction) ** 0.5),
            "r2": float(r2_score(y_test, prediction)),
        },
        "limitations": [
            "The benchmark contains pasta product sales and is not representative of every grocery category.",
            "The source data does not contain observed inventory, expiry, or food-waste labels.",
            "Stock-at-risk is a transparent heuristic based on forecast demand and user-entered stock/expiry, not a learned spoilage probability.",
        ],
    }

    artifact_dir = ROOT / "backend" / "app" / "ml" / "artifacts"
    artifact_dir.mkdir(parents=True, exist_ok=True)
    model_path = artifact_dir / "demand_pipeline.joblib"
    report_path = artifact_dir / "evaluation.json"

    joblib.dump(search.best_estimator_, model_path)
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    # Verify persistence by loading the exact artifact written above.
    reloaded = joblib.load(model_path)
    reload_prediction = float(reloaded.predict(X_test.iloc[:1])[0])

    print("\nMODEL EVALUATION")
    print(json.dumps(report, indent=2))
    print(f"\nJoblib reload check prediction: {reload_prediction:.3f}")
    print(f"Saved model: {model_path}")
    print(f"Saved evaluation: {report_path}")
    print("\nTraining completed successfully.")


if __name__ == "__main__":
    main()
