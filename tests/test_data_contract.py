import pandas as pd

def test_schema_contract():
    df = pd.read_csv("sample/curated.csv", nrows=10)
    expected = {"feature_1", "feature_2", "feature_3", "target"}
    assert set(df.columns) == expected
