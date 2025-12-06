import pandas as pd
from src.preprocess import clean_data

def test_clean_data():
    df = pd.DataFrame({"sales": [100, None]})
    cleaned = clean_data(df)
    assert cleaned.isna().sum().sum() == 0
