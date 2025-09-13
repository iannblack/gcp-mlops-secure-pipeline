from __future__ import annotations
import os, json
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score
import joblib

from data import load_curated
from model import make_model
from utils import emit_event

DATA_URI = os.environ.get("DATA_URI", "sample/curated.csv")
MODEL_DIR = os.environ.get("MODEL_DIR", "artifacts")
METRICS_PATH = os.path.join(MODEL_DIR, "metrics.json")
MODEL_PATH = os.path.join(MODEL_DIR, "model.joblib")

EXPECTED_SCHEMA = {"feature_1", "feature_2", "feature_3", "target"}

def main():
    df = load_curated(DATA_URI, expected=EXPECTED_SCHEMA)

    y = df.pop("target")
    X_train, X_test, y_train, y_test = train_test_split(df, y, test_size=0.2, random_state=42)

    model = make_model()
    model.fit(X_train, y_train)

    prob = model.predict_proba(X_test)[:, 1]
    auc = roc_auc_score(y_test, prob)

    os.makedirs(MODEL_DIR, exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    with open(METRICS_PATH, "w") as f:
        json.dump({"roc_auc": float(auc)}, f)

    emit_event("training_complete", roc_auc=float(auc), model_path=MODEL_PATH)

if __name__ == "__main__":
    main()
