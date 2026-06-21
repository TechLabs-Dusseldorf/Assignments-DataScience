import pandas as pd
import numpy as np

def load_data(file_path: str) -> pd.DataFrame:
    df = pd.read_csv(file_path)
    return df

def clean_age(df: pd.DataFrame) -> pd.DataFrame:
    median_age = df["Age"].median()
    df["Age"] = df["Age"].fillna(median_age)
    return df

def convert_types(df: pd.DataFrame) -> pd.DataFrame:
    bool_map = {True: True, False: False, "True": True, "False": False}
    for col in ["CryoSleep", "VIP"]:
        df[col] = df[col].map(bool_map).fillna(False).astype(bool)
    return df

if __name__ == "__main__":
    try:
        data = load_data("data/train.csv")
        data = clean_age(data)
        data = convert_types(data)
        print("Basic cleaning successful!")
        print(data.head())
    except Exception as e:
        print(f"Error during execution: {e}")