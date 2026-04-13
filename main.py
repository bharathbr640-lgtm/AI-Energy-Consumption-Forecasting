from src.data_loader import load_data
from src.preprocess import clean_data
from src.feature_engineering import create_features
from src.model import train_model
from src.evaluate import evaluate
from src.visualize import plot_predictions, plot_energy_trend

def main():
    df = load_data("data/energy.csv")

    df = clean_data(df)
    df = create_features(df)

    model, X_test, y_test = train_model(df)

    rmse, r2, preds = evaluate(model, X_test, y_test)

    print("Model Performance:")
    print("RMSE:", rmse)
    print("R2 Score:", r2)

    # ✅ ADD THIS (VERY IMPORTANT)
    plot_predictions(y_test, preds)
    plot_energy_trend(df)

if __name__ == "__main__":
    main()