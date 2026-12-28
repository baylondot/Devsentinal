from fastapi import APIRouter
from backend.app.db.repository import list_inventory
from backend.app.ml.service import model_service

router = APIRouter(prefix="/api/analytics",tags=["analytics"])

@router.get("/summary")
def summary():
    items = list_inventory()
    return {
        "total_skus":len(items),
        "total_units":round(sum(float(x["quantity"]) for x in items),1),
        "inventory_value":round(sum(float(x["quantity"])*float(x["unit_cost"]) for x in items),2),
        "expiring_soon":sum(int(x["days_to_expiry"])<=3 for x in items),
        "model_ready":model_service.ready
    }
