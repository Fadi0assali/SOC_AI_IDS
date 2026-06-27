import os
from pathlib import Path

import joblib
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT / "ml" / "model.pkl"
SCALER_PATH = ROOT / "ml" / "scaler.pkl"


def _ensure_model_loaded():
    if not MODEL_PATH.exists() or not SCALER_PATH.exists():
        from ml.auto_model_builder import build_model

        build_model()

    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    return model, scaler


def predict(features):
    model, scaler = _ensure_model_loaded()
    scaled_features = scaler.transform(features)

    pred = model.predict(scaled_features)[0]
    prob = model.predict_proba(scaled_features)[0][pred]

    risk = int(prob * 100)

    return pred, prob, risk