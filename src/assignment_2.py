import pandas as pd
import numpy as np

def calculate_total_spending(df: pd.DataFrame) -> pd.DataFrame:
    spend_cols = ["RoomService", "FoodCourt", "ShoppingMall", "Spa", "VRDeck"]
    df["TotalSpending"] = df[spend_cols].fillna(0).sum(axis=1)
    return df

def parse_cabin(df: pd.DataFrame) -> pd.DataFrame:
    parts = df["Cabin"].str.split("/", expand=True)
    df["Deck"] = parts[0]
    df["CabinNum"] = pd.to_numeric(parts[1], errors="coerce")
    df["Side"] = parts[2]
    return df

def filter_outliers_iqr(df: pd.DataFrame, column_name: str) -> pd.DataFrame:
    q1 = df[column_name].quantile(0.25)
    q3 = df[column_name].quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    return df[(df[column_name] >= lower) & (df[column_name] <= upper)]

if __name__ == "__main__":
    try:
        print("Assignment 2 template ready for implementation.")
    except Exception as e:
        print(f"Error: {e}")