import numpy as np
import pandas as pd

np.random.seed(42)

n = 5000
time = pd.date_range(start="2024-01-01", periods=n, freq="min")

data = pd.DataFrame({
    "timestamp": time,
    "temperature": np.random.normal(30, 2, n),
    "battery_voltage": np.random.normal(28, 0.5, n),
    "solar_current": np.random.normal(5, 0.4, n),
    "signal_strength": np.random.normal(-70, 3, n),
})

anomaly_indices = np.random.choice(n, 120, replace=False)

data.loc[anomaly_indices, "temperature"] += np.random.normal(15, 3, 120)
data.loc[anomaly_indices, "battery_voltage"] -= np.random.normal(5, 1, 120)
data.loc[anomaly_indices, "signal_strength"] -= np.random.normal(20, 5, 120)

data["anomaly"] = 0
data.loc[anomaly_indices, "anomaly"] = 1

data.to_csv("data/telemetry.csv", index=False)

print("telemetry.csv generated successfully")

