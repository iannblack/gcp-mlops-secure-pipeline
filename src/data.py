from __future__ import annotations
import os
from io import StringIO
from typing import Optional
import pandas as pd
from loguru import logger

try:
    from google.cloud import storage  # type: ignore
    _GCS_AVAILABLE = True
except Exception:
    _GCS_AVAILABLE = False


def read_csv_any(uri: str) -> pd.DataFrame:
    """Load CSV from local path or GCS (gs://bucket/path.csv)."""
    if uri.startswith("gs://"):
        if not _GCS_AVAILABLE:
            raise RuntimeError("google-cloud-storage not installed")
        bucket_name = uri.split("/", 3)[2]
        blob_path = uri.split("/", 3)[3]
        client = storage.Client()
        blob = client.bucket(bucket_name).blob(blob_path)
        content = blob.download_as_text()
        return pd.read_csv(StringIO(content))
    return pd.read_csv(uri)


def validate_schema(df: pd.DataFrame, expected: set[str]) -> None:
    cols = set(df.columns)
    if cols != expected:
        missing = expected - cols
        extra = cols - expected
        raise ValueError(f"Schema mismatch. Missing={missing}, Extra={extra}")


def limit_rows(df: pd.DataFrame, max_rows: int = 5_000_000) -> pd.DataFrame:
    if len(df) > max_rows:
        raise ValueError("Dataset too large for allowed job policy")
    return df


def load_curated(uri: str, expected: Optional[set[str]] = None) -> pd.DataFrame:
    logger.info(f"Loading dataset from {uri}")
    df = read_csv_any(uri)
    df = limit_rows(df)
    if expected:
        validate_schema(df, expected)
    return df
