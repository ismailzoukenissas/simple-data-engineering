from config.settigns import API_URL, RAW_DATA_PATH, PROCESSED_DATA_PATH
from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data

def run_pipeline():
    # 🔹 Extract
    df_raw = extract_data(API_URL)
    load_data(df_raw, RAW_DATA_PATH)
    print(f"[INFO] Raw data saved to {RAW_DATA_PATH}")

    # 🔹 Transform
    df_clean = transform_data(df_raw)
    load_data(df_clean, PROCESSED_DATA_PATH)
    print(f"[INFO] Clean data saved to {PROCESSED_DATA_PATH}")
