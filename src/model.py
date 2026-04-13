from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

def train_model(df):
    # Features (inputs)
    X = df[['hour', 'day', 'month', 'lag_1', 'lag_2', 'lag_3']]

    # Target (output)
    y = df['energy']

    # Split data (80% train, 20% test)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Create model
    model = RandomForestRegressor(n_estimators=100, random_state=42)

    # Train model
    model.fit(X_train, y_train)

    return model, X_test, y_test