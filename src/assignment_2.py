import pandas as pd
import numpy as np


def calculate_total_spending(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create a new column 'TotalSpending' by summing up:
    'RoomService', 'FoodCourt', 'ShoppingMall', 'Spa', and 'VRDeck'.
    Handle missing values by treating them as 0 before summing.
    Should return the modified DataFrame.
    """
    spending_cols = ['RoomService', 'FoodCourt', 'ShoppingMall', 'Spa', 'VRDeck']
    df['TotalSpending'] = df[spending_cols].fillna(0).sum(axis=1)
    return df


def parse_cabin(df: pd.DataFrame) -> pd.DataFrame:
    """
    The 'Cabin' column is in the format 'Deck/Num/Side' (e.g., 'B/0/P').
    Split this into three new columns: 'Deck', 'CabinNum', and 'Side'.
    If 'Cabin' is NaN, these new columns should also be NaN.
    'CabinNum' should be converted to numeric (float or int).
    Should return the modified DataFrame.
    """
    split_cols = df['Cabin'].str.split('/', expand=True)

    df['Deck'] = split_cols[0]
    df['CabinNum'] = pd.to_numeric(split_cols[1], errors='coerce')
    df['Side'] = split_cols[2]

    return df


def filter_outliers_iqr(df: pd.DataFrame, column_name: str) -> pd.Series:
    """
    Identify and remove outliers in the specified column using the IQR method.
    - Calculate Q1 (25th percentile) and Q3 (75th percentile).
    - Calculate IQR = Q3 - Q1.
    - Define bounds: Lower = Q1 - 1.5 * IQR, Upper = Q3 + 1.5 * IQR.
    - Keep only rows where the column value is within [Lower, Upper].
    Should return a Series containing the filtered column values.
    """
    q1 = df[column_name].quantile(0.25)
    q3 = df[column_name].quantile(0.75)
    iqr = q3 - q1

    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr

    mask = df[column_name].between(lower_bound, upper_bound)
    return df.loc[mask, column_name]


if __name__ == "__main__":
    try:
        # --- Simple mock data to sanity-check the functions ---
        data = {
            'RoomService': [10, np.nan, 5, 1000],
            'FoodCourt': [20, 5, np.nan, 2000],
            'ShoppingMall': [0, 0, 0, 3000],
            'Spa': [5, np.nan, 2, 1500],
            'VRDeck': [1, 1, 1, 500],
            'Cabin': ['B/0/P', 'F/12/S', np.nan, 'A/3/P'],
        }
        df = pd.DataFrame(data)

        df = calculate_total_spending(df)
        print("After calculate_total_spending:")
        print(df[['RoomService', 'FoodCourt', 'ShoppingMall', 'Spa', 'VRDeck', 'TotalSpending']])
        print()

        df = parse_cabin(df)
        print("After parse_cabin:")
        print(df[['Cabin', 'Deck', 'CabinNum', 'Side']])
        print()

        filtered = filter_outliers_iqr(df, 'TotalSpending')
        print("After filter_outliers_iqr on 'TotalSpending':")
        print(filtered)

    except Exception as e:
        print(f"Error: {e}")
