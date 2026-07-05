import pandas as pd
import numpy as np

def calculate_total_spending(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create a new column 'TotalSpending' by summing up:
    'RoomService', 'FoodCourt', 'ShoppingMall', 'Spa', and 'VRDeck'.
    Handle missing values by treating them as 0 before summing.
    Should return the modified DataFrame.
    """

    spending_columns = ['RoomService', 'FoodCourt', 'ShoppingMall', 'Spa', 'VRDeck']
    df['TotalSpending'] = df[spending_columns].fillna(0).sum(axis=1)
    return df

def parse_cabin(df: pd.DataFrame) -> pd.DataFrame:
    """
    The 'Cabin' column is in the format 'Deck/Num/Side' (e.g., 'B/0/P').
    Split this into three new columns: 'Deck', 'CabinNum', and 'Side'.
    If 'Cabin' is NaN, these new columns should also be NaN.
    'CabinNum' should be converted to numeric (float or int).
    Should return the modified DataFrame.
    """

    df[['Deck', 'CabinNum', 'Side']] = df['Cabin'].str.split('/', expand=True)
    df['CabinNum'] = df['CabinNum'].astype(float)
    return df

def filter_outliers_iqr(df: pd.DataFrame, column_name: str) -> pd.DataFrame:
    """
    Identify and remove outliers in the specified column using the IQR method.
    - Calculate Q1 (25th percentile) and Q3 (75th percentile).
    - Calculate IQR = Q3 - Q1.
    - Define bounds: Lower = Q1 - 1.5 * IQR, Upper = Q3 + 1.5 * IQR.
    - Keep only rows where the column value is within [Lower, Upper].
    Should return a Series containing the filtered column values.
    """

    Q1_percentile = 0.25
    Q3_percentile = 0.75
    Q1, Q3 = df[column_name].quantile([Q1_percentile, Q3_percentile])
    print(Q1, Q3)

    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    print(IQR, lower_bound, upper_bound)

    df = df[(df[column_name] >= lower_bound) & (df[column_name] <= upper_bound)]
    return df


if __name__ == "__main__":
    # Test your logic here
    try:
        # Workaround to not break tests
        from assignment_1 import *

        data = load_data("data/train.csv")
        data = clean_age(data)
        data = convert_types(data)
        print("Basic cleaning successful!")
        print(data.head())

        data = calculate_total_spending(data)
        print(data.head())
        data = parse_cabin(data)
        print(data.head())

        data = pd.DataFrame({'val': [1, 10, 11, 12, 13, 14, 15, 100]})
        data = filter_outliers_iqr(data, 'val')
        print(data)

    except Exception as e:
        print(f"Error: {e}")
