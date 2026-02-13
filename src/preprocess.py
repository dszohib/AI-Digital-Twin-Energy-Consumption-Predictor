import pandas as pd


def preprocess_data(df):
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    df["hour"] = df["timestamp"].dt.hour
    df["day"] = df["timestamp"].dt.day
    df["month"] = df["timestamp"].dt.month
    df["weekday"] = df["timestamp"].dt.weekday

    df["is_weekend"] = df["weekday"].apply(lambda x: 1 if x >= 5 else 0)

    df["lag_1"] = df["energy_kwh"].shift(1)
    df["lag_2"] = df["energy_kwh"].shift(2)
    df["rolling_mean_3"] = df["energy_kwh"].rolling(3).mean()

    df.dropna(inplace=True)

    return df
