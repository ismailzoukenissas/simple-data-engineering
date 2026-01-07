import pandas as pd
from src.transform import transform_data

def test_transform():
    df = pd.DataFrame({
        "id": [1],
        "name": ["Ali"],
        "email": ["a@test.com"],
        "username": ["ali"]
    })

    result = transform_data(df)
    assert "full_name" in result.columns
