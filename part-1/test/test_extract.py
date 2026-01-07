from src.extract import extract_data
from config.settigns import API_URL

def test_extract():
    df = extract_data(API_URL)
    assert not df.empty
