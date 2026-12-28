from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from backend.app.ml.features import NUMERIC, CATEGORICAL

def build_pipeline():
    numeric = Pipeline([
        ("imputer",SimpleImputer(strategy="median")),
        ("scaler",StandardScaler())
    ])
    categorical = Pipeline([
        ("imputer",SimpleImputer(strategy="most_frequent")),
        ("onehot",OneHotEncoder(handle_unknown="ignore"))
    ])
    preprocess = ColumnTransformer([
        ("numeric",numeric,NUMERIC),
        ("categorical",categorical,CATEGORICAL)
    ])
    return Pipeline([
        ("preprocessor",preprocess),
        ("model",RandomForestRegressor(random_state=42,n_jobs=-1))
    ])
