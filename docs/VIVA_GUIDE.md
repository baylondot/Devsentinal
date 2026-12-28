# Viva guide

1. **Why Pipeline?** It bundles preprocessing and estimator so the same transformations are applied at training and inference, and preprocessing is refitted inside each CV fold.
2. **Why chronological holdout?** The task forecasts future demand. Randomly mixing dates risks temporal leakage.
3. **Why TimeSeriesSplit?** Each fold trains on earlier observations and validates on later observations.
4. **Why GridSearchCV?** It systematically compares a declared hyperparameter grid using cross-validation.
5. **Why MAE, RMSE and R²?** MAE is interpretable in units, RMSE penalises large errors, and R² is a relative fit statistic.
6. **Why isn't waste risk a classifier probability?** The public dataset contains no observed waste labels. The project does not invent them.
7. **How is joblib verified?** The training script saves the fitted pipeline, reloads it, and predicts on a held-out sample.
