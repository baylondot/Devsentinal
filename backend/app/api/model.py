from fastapi import APIRouter
from backend.app.ml.service import model_service

router = APIRouter(prefix="/api/model",tags=["model"])

@router.get("/report")
def report():
    return {
        "ready":model_service.ready,
        "report":model_service.report,
        "pipeline_steps":["ColumnTransformer preprocessing","RandomForestRegressor"],
        "cv_strategy":"TimeSeriesSplit",
        "test_strategy":"Chronological holdout, latest 20% of day indices"
    }
