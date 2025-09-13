from __future__ import annotations
from sklearn.linear_model import LogisticRegression

def make_model():
    """Return a baseline logistic regression model (replace with your architecture)."""
    return LogisticRegression(max_iter=1000)
