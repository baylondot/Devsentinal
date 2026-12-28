# ML methodology

## Task
Forecast next-day SKU sales quantity from public historical daily sales and promotion series.

## Feature engineering
For each SKU, rows are sorted by source row order (chronological order in the UCI data). Predictors are constructed using information available at day t:
- SKU and brand identifiers.
- Next-day promotion indicator supplied by the dataset.
- Current-day sales (`lag_1`).
- Sales six row-steps earlier (`lag_7`, representing the prior weekly cycle relative to the target day).
- Seven-observation rolling mean and standard deviation ending at day t.
- Sequential day index modulo seven.

Target is sales at day t+1. The row order is used as a time index; it is not represented as a verified calendar date.

## One end-to-end Pipeline
`ColumnTransformer` preprocesses numeric and categorical columns. Numeric columns receive median imputation and standard scaling. Categorical columns receive most-frequent imputation and one-hot encoding with unknown-category handling. The final estimator is `RandomForestRegressor`.

## Validation
The latest 20% of unique day indices are held out chronologically. `GridSearchCV` uses `TimeSeriesSplit(n_splits=3)` on the earlier training period. The selected pipeline is refit on the full training period and evaluated once on the untouched test period.

Metrics: MAE (units), RMSE (penalises large misses), and R² (relative fit against a mean baseline).

## Waste-risk calculation
The model forecasts next-day demand. The app calculates:
- projected sales before expiry = predicted daily demand × days remaining
- estimated surplus = max(0, stock − projected sales)
- risk score = estimated surplus / stock × 100

This is an interpretable operational heuristic, not a learned spoilage probability. The benchmark contains no actual expiry, stock-on-hand, or waste labels. A real deployment needs local sales, stock snapshots, expiry dates and waste-event records.

## Limitations
The benchmark is pasta-focused and comes from one Italian grocery context. Transfer to other products, stores or countries requires local validation and retraining. Demand forecasts are not guaranteed to represent future sales where stock-outs or supply constraints occur.
