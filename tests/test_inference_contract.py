import joblib, pandas as pd

def test_inference_signature():
    model = joblib.load("artifacts/model.joblib")
    sample = pd.DataFrame({"feature_1":[0.1],"feature_2":[1.2],"feature_3":[3.4]})
    prob = model.predict_proba(sample)[:, 1]
    assert 0.0 <= prob[0] <= 1.0
