import json
import joblib
import pandas as pd
from backend.app.core.config import MODEL_PATH, REPORT_PATH
from backend.app.ml.features import FEATURES

class DemandModel:
    def __init__(self):
        self.pipeline = None
        self.report = None
        self.load()

    def load(self):
        if MODEL_PATH.exists():
            self.pipeline = joblib.load(MODEL_PATH)
        if REPORT_PATH.exists():
            self.report = json.loads(REPORT_PATH.read_text(encoding="utf-8"))

    @property
    def ready(self):
        return self.pipeline is not None

    def predict(self, features):
        if not self.ready:
            raise RuntimeError("Model not trained. Run python backend/scripts/train_model.py.")
        row = {name:features[name] for name in FEATURES}
        return max(0.0,float(self.pipeline.predict(pd.DataFrame([row]))[0]))

model_service = DemandModel()
