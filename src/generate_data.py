import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

from config import DATA_PATH


def generate_energy_data(days=60):
    print("⚡ Generating Smart Building IoT Energy Dataset...")

    start_date = datetime.now() - timedelta(days=days)

    timestamps = []
    temp = []
    humidity = []
    occupancy = []
    energy = []

    for i in range(days * 24):
        current_time = start_date + timedelta(hours=i)

        hour = current_time.hour
        weekday = current_time.weekday()

        # Simulate temperature
        base_temp = 24 + 6 * np.sin(2 * np.pi * hour / 24)
        temperature = base_temp + random.uniform(-1, 1)

        # Simulate humidity
        hum = 45 + 10 * np.cos(2 * np.pi * hour / 24) + random.uniform(-2, 2)

        # Occupancy simulation (office building)
        if weekday < 5 and 9 <= hour <= 18:
            occ = random.randint(50, 200)
        else:
            occ = random.randint(0, 20)

        # Energy consumption depends on occupancy + temp
        energy_use = (occ * 0.05) + (temperature * 1.5) + random.uniform(-2, 2)

        # Inject random anomaly spikes
        if random.random() < 0.02:
            energy_use += random.uniform(40, 80)

        timestamps.append(current_time)
        temp.append(round(temperature, 2))
        humidity.append(round(hum, 2))
        occupancy.append(occ)
        energy.append(round(energy_use, 2))

    df = pd.DataFrame({
        "timestamp": timestamps,
        "temperature": temp,
        "humidity": humidity,
        "occupancy": occupancy,
        "energy_kwh": energy
    })

    df.to_csv(DATA_PATH, index=False)
    print("✅ Data saved at:", DATA_PATH)


if __name__ == "__main__":
    generate_energy_data()
