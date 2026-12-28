import pandas as pd
from backend.app.ml.pipeline import build_pipeline
from backend.app.ml.features import FEATURES

def test_pipeline_has_preprocessor_and_estimator():
    pipeline = build_pipeline()
    assert "preprocessor" in pipeline.named_steps
    assert "model" in pipeline.named_steps

def test_pipeline_fits_and_predicts():
    rows=[]
    for i in range(40):
        rows.append({
            "sku":f"SKU-{i%3}","brand":f"B{i%2}",
            "promotion_next_day":i%2,"lag_1":i%7+1,
            "lag_7":i%5+1,"rolling_mean_7":i%6+1,
            "rolling_std_7":1.0,"day_of_week":i%7
        })
    X=pd.DataFrame(rows)[FEATURES]
    y=pd.Series([float(i%9) for i in range(40)])
    pipeline=build_pipeline().fit(X,y)
    assert len(pipeline.predict(X.iloc[:2]))==2
