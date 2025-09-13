from __future__ import annotations
import json
from loguru import logger

SAFE_NUMERIC_LIMIT = 1e9

def sanitize_numeric(v):
    if abs(float(v)) > SAFE_NUMERIC_LIMIT:
        raise ValueError("numeric input out of allowed range")
    return v

def emit_event(event: str, **kwargs):
    payload = {"event": event, **kwargs}
    logger.info(payload)
    print(json.dumps(payload))
