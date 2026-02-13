import pandas as pd

from config import DATA_PATH, ALERTS_PATH
from preprocess import preprocess_data


def detect_anomalies(threshold=2.5):
    print("🚨 Detecting anomalies in energy consumption...")

    df = pd.read_csv(DATA_PATH)
    df = preprocess_data(df)

    mean_energy = df["energy_kwh"].mean()
    std_energy = df["energy_kwh"].std()

    df["z_score"] = (df["energy_kwh"] - mean_energy) / std_energy
    anomalies = df[df["z_score"].abs() > threshold].copy()

    anomalies.to_csv(ALERTS_PATH, index=False)

    print(f"⚠️ Total anomalies detected: {len(anomalies)}")
    print("✅ Alerts saved:", ALERTS_PATH)


if __name__ == "__main__":
    detect_anomalies()
