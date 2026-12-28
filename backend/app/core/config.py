import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATABASE_PATH = Path(os.getenv("SHELFLIFE_DATABASE_PATH", ROOT / "shelflife.db"))
MODEL_PATH = Path(os.getenv(
    "SHELFLIFE_MODEL_PATH",
    ROOT / "backend" / "app" / "ml" / "artifacts" / "demand_pipeline.joblib"
))
REPORT_PATH = MODEL_PATH.with_name("evaluation.json")

DEFAULT_CORS_ORIGINS = (
    "http://127.0.0.1:5500,"
    "http://localhost:5500,"
    "https://shelflife-tool.netlify.app"
)
CORS_ORIGINS = [
    origin.strip()
    for origin in os.getenv("SHELFLIFE_CORS_ORIGINS", DEFAULT_CORS_ORIGINS).split(",")
    if origin.strip()
]
