import pandas as pd

def create_features(df):
    # Combine Date + Time with correct format (VERY IMPORTANT)
    df['timestamp'] = pd.to_datetime(
        df['Date'] + ' ' + df['Time'],
        dayfirst=True,   # Fix for DD/MM/YYYY format
        errors='coerce'  # Handles invalid rows safely
    )

    # Drop rows where timestamp failed
    df.dropna(subset=['timestamp'], inplace=True)

    # Extract time-based features
    df['hour'] = df['timestamp'].dt.hour
    df['day'] = df['timestamp'].dt.day
    df['month'] = df['timestamp'].dt.month

    # Rename target column to simple name
    df.rename(columns={'Global_active_power': 'energy'}, inplace=True)
    df['lag_1'] = df['energy'].shift(1)
    df['lag_2'] = df['energy'].shift(2)
    df['lag_3'] = df['energy'].shift(3)
    df.dropna(inplace=True)
    
    return df