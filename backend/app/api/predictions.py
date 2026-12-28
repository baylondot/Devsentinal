from fastapi import APIRouter,HTTPException
from backend.app.api.schemas import ForecastRequest,RiskRequest
from backend.app.ml.service import model_service
from backend.app.ml.risk import calculate_stock_risk

router = APIRouter(prefix="/api/predictions",tags=["predictions"])

@router.post("/forecast")
def forecast(payload:ForecastRequest):
    if not model_service.ready:
        raise HTTPException(503,"ML model unavailable. Train it first.")
    try:
        value = model_service.predict(payload.model_dump())
        return {"predicted_next_day_demand":round(value,2),"unit":"units","model":"RandomForestRegressor"}
    except Exception as exc:
        raise HTTPException(422,str(exc))

@router.post("/risk")
def risk(payload:RiskRequest):
    if not model_service.ready:
        raise HTTPException(503,"ML model unavailable. Train it first.")
    values = payload.model_dump()
    quantity,days = values.pop("quantity"),values.pop("days_to_expiry")
    try:
        forecast_value = model_service.predict(values)
        return {"predicted_next_day_demand":round(forecast_value,2),**calculate_stock_risk(quantity,forecast_value,days)}
    except Exception as exc:
        raise HTTPException(422,str(exc))
