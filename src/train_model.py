import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

from config import DATA_PATH, MODEL_PATH, REPORT_PATH
from preprocess import preprocess_data


def train_model():
    print("🚀 Training Energy Forecast Model...")

    df = pd.read_csv(DATA_PATH)
    df = preprocess_data(df)

    features = [
        "temperature", "humidity", "occupancy",
        "hour", "weekday", "is_weekend",
        "lag_1", "lag_2", "rolling_mean_3"
    ]

    X = df[features]
    y = df["energy_kwh"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestRegressor(n_estimators=300, random_state=42)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)

    mae = mean_absolute_error(y_test, preds)
    mse = mean_squared_error(y_test, preds)

    print("✅ MAE:", mae)
    print("✅ MSE:", mse)

    joblib.dump(model, MODEL_PATH)

    with open(REPORT_PATH, "w") as f:
        f.write("AI DIGITAL TWIN ENERGY REPORT\n")
        f.write("=================================\n\n")
        f.write(f"MAE: {mae}\n")
        f.write(f"MSE: {mse}\n")

    print("✅ Model saved:", MODEL_PATH)
    print("📌 Report saved:", REPORT_PATH)


if __name__ == "__main__":
    train_model()
