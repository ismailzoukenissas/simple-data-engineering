import requests
import pandas as pd

def extract_data(api_url):
    response = requests.get(api_url)
    return pd.DataFrame(response.json())
