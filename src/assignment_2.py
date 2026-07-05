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
    cabin_parts = df['Cabin'].str.split('/', expand=True)
    df['Deck'] = cabin_parts[0]
    df['CabinNum'] = pd.to_numeric(cabin_parts[1], errors='coerce')
    df['Side'] = cabin_parts[2]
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
 
    mask = (df[column_name] >= lower_bound) & (df[column_name] <= upper_bound)
    return df[mask]

if __name__ == "__main__":
    # Test the logic with mock data
    try:
        mock_data = pd.DataFrame({
            'Cabin': ['B/0/P', 'F/1/S', np.nan, 'A/3/P', 'G/2/S'],
            'RoomService': [100.0, np.nan, 50.0, 0.0, 20.0],
            'FoodCourt': [np.nan, 200.0, 30.0, 10.0, 5.0],
            'ShoppingMall': [25.0, 0.0, np.nan, 15.0, 0.0],
            'Spa': [0.0, 50.0, 10.0, np.nan, 5000.0],
            'VRDeck': [10.0, 5.0, 0.0, 20.0, np.nan],
        })
 
        df = calculate_total_spending(mock_data)
        print("After calculate_total_spending:")
        print(df[['TotalSpending']], "\n")
 
        df = parse_cabin(df)
        print("After parse_cabin:")
        print(df[['Cabin', 'Deck', 'CabinNum', 'Side']], "\n")
 
        filtered = filter_outliers_iqr(df, 'TotalSpending')
        print("After filter_outliers_iqr on 'TotalSpending':")
        print(filtered[['TotalSpending']])
        print(f"\nRows before: {len(df)}, rows after: {len(filtered)}")
 
    except Exception as e:
        print(f"Error: {e}")
