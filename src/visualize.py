import matplotlib.pyplot as plt
import os

def plot_predictions(y_test, preds):
    print("Running plot_predictions...")

    os.makedirs("images", exist_ok=True)

    plt.figure(figsize=(12, 6))

    plt.plot(y_test.values[:200], label="Actual")
    plt.plot(preds[:200], label="Predicted")

    plt.title("Actual vs Predicted Energy Consumption")
    plt.xlabel("Samples")
    plt.ylabel("Energy")
    plt.legend()

    save_path = "images/prediction.png"
    plt.savefig(save_path)
    print(f"Saved: {save_path}")

    plt.close()  # better than show()


def plot_energy_trend(df):
    print("Running plot_energy_trend...")

    os.makedirs("images", exist_ok=True)

    plt.figure(figsize=(12, 6))

    plt.plot(df['timestamp'][:500], df['energy'][:500])

    plt.title("Energy Consumption Over Time")
    plt.xlabel("Time")
    plt.ylabel("Energy")

    save_path = "images/trend.png"
    plt.savefig(save_path)
    print(f"Saved: {save_path}")

    plt.close()