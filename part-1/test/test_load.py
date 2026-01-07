import pandas as pd
from src.load import load_data

def test_load(tmp_path):
    df = pd.DataFrame({"a": [1, 2]})
    file_path = tmp_path / "test.csv"
    load_data(df, file_path)
    assert file_path.exists()
