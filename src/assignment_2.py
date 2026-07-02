import pandas as pd
import numpy as np


def calculate_total_spending(df: pd.DataFrame) -> pd.DataFrame:
    spending_columns = ['RoomService', 'FoodCourt', 'ShoppingMall', 'Spa', 'VRDeck']
    existing_columns = [col for col in spending_columns if col in df.columns]

    df['TotalSpending'] = df[existing_columns].fillna(0).sum(axis=1)

    return df


def parse_cabin(df: pd.DataFrame) -> pd.DataFrame:
    cabin_split = df['Cabin'].str.split('/', expand=True)

    df['Deck'] = cabin_split[0]
    df['CabinNum'] = pd.to_numeric(cabin_split[1], errors='coerce')
    df['Side'] = cabin_split[2]

    return df


def filter_outliers_iqr(df: pd.DataFrame, column_name: str) -> pd.DataFrame:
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
