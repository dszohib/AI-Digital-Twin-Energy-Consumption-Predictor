import os
from generate_data import generate_energy_data
from train_model import train_model
from anomaly_detector import detect_anomalies
from forecast import forecast_next


def run_pipeline():
    print("🚀 Running AI Digital Twin Energy Consumption Pipeline...\n")

    if not os.path.exists("data/energy_iot_data.csv"):
        generate_energy_data(days=60)

    train_model()
    detect_anomalies(threshold=2.5)
    forecast_next()

    print("\n✅ Pipeline Completed Successfully!")


if __name__ == "__main__":
    run_pipeline()
