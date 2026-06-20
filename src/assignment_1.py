import pandas as pd
import numpy as np

def load_data(file_path: str) -> pd.DataFrame:
    return pd.read_csv(file_path)

def clean_age(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    median_age = df['Age'].median()
    df['Age'] = df['Age'].fillna(median_age)
    return df

def convert_types(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df['CryoSleep'] = df['CryoSleep'].fillna(False).astype(bool)
    df['VIP'] = df['VIP'].fillna(False).astype(bool)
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