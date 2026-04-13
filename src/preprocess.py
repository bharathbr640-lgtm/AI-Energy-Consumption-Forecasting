import pandas as pd

def clean_data(df):
    # Replace '?' with NaN
    df.replace('?', pd.NA, inplace=True)

    # Drop missing values
    df.dropna(inplace=True)

    # Convert to numeric
    df['Global_active_power'] = df['Global_active_power'].astype(float)

    return df