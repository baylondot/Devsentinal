from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.app.core.config import CORS_ORIGINS
from backend.app.db.database import init_db
from backend.app.api import inventory,predictions,analytics,model

app = FastAPI(title="ShelfLife API",version="1.0.0",
              description="Inventory intelligence and next-day grocery demand forecasting.")
app.add_middleware(
    CORSMiddleware,allow_origins=CORS_ORIGINS,allow_credentials=False,
    allow_methods=["*"],allow_headers=["*"]
)

@app.on_event("startup")
def startup():
    init_db()

@app.get("/api/health")
def health():
    from backend.app.ml.service import model_service
    return {"status":"ok","service":"ShelfLife API","model_ready":model_service.ready}

app.include_router(inventory.router)
app.include_router(predictions.router)
app.include_router(analytics.router)
app.include_router(model.router)
