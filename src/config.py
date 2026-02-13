import os

DATA_PATH = "data/energy_iot_data.csv"

MODEL_PATH = "models/energy_forecast_model.pkl"
REPORT_PATH = "outputs/evaluation_report.txt"
ALERTS_PATH = "outputs/anomaly_alerts.csv"

os.makedirs("data", exist_ok=True)
os.makedirs("models", exist_ok=True)
os.makedirs("outputs", exist_ok=True)
