import pandas as pd
import numpy as np

def calculate_total_spending(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create a new column 'TotalSpending' by summing up:
    'RoomService', 'FoodCourt', 'ShoppingMall', 'Spa', and 'VRDeck'.
    Handle missing values by treating them as 0 before summing.
    Should return the modified DataFrame.
    """
    spending_columns = ["RoomService", "FoodCourt", "ShoppingMall", "Spa", "VRDeck"]

    df["TotalSpending"] = df[spending_columns].fillna(0).sum(axis=1)

    return df

def parse_cabin(df: pd.DataFrame) -> pd.DataFrame:
    """
    The 'Cabin' column is in the format 'Deck/Num/Side' (e.g., 'B/0/P').
    Split this into three new columns: 'Deck', 'CabinNum', and 'Side'.
    If 'Cabin' is NaN, these new columns should also be NaN.
    'CabinNum' should be converted to numeric (float or int).
    Should return the modified DataFrame.
    """
    cabin_parts = df["Cabin"].str.split("/", expand=True)

    df["Deck"] = cabin_parts[0]
    df["CabinNum"] = pd.to_numeric(cabin_parts[1], errors="coerce")
    df["Side"] = cabin_parts[2]

    return df

def filter_outliers_iqr(df: pd.DataFrame, column_name: str) -> pd.DataFrame:
    """
    Identify and remove outliers in the specified column using the IQR method.
    - Calculate Q1 (25th percentile) and Q3 (75th percentile).
    - Calculate IQR = Q3 - Q1.
    - Define bounds: Lower = Q1 - 1.5 * IQR, Upper = Q3 + 1.5 * IQR.
    - Keep only rows where the column value is within [Lower, Upper].
    Should return the filtered DataFrame.
    """
    q1 = df[column_name].quantile(0.25)
    q3 = df[column_name].quantile(0.75)

    iqr = q3 - q1

    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr

    filtered_df = df[
        (df[column_name] >= lower_bound) &
        (df[column_name] <= upper_bound)
    ]

    return filtered_df

if __name__ == "__main__":
    # Test your logic here
    try:
        print("Assignment 2 template ready for implementation.")
    except Exception as e:
        print(f"Error: {e}")