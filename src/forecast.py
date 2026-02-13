import pandas as pd
import joblib

from config import DATA_PATH, MODEL_PATH
from preprocess import preprocess_data


def forecast_next():
    model = joblib.load(MODEL_PATH)

    df = pd.read_csv(DATA_PATH)
    df = preprocess_data(df)

    last_row = df.iloc[-1]

    features = [
        "temperature", "humidity", "occupancy",
        "hour", "weekday", "is_weekend",
        "lag_1", "lag_2", "rolling_mean_3"
    ]

    X_last = last_row[features].values.reshape(1, -1)

    prediction = model.predict(X_last)[0]

    print("📌 Next Hour Energy Forecast:", round(prediction, 2), "kWh")


if __name__ == "__main__":
    forecast_next()
