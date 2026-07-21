import pandas as pd

data = pd.read_csv("telemetry_data.csv")

print("Spacecraft Telemetry Report")
print("---------------------------")

print(data.describe())

temperature_limit = 50
voltage_limit = 11.0
signal_limit = 70

issues = []

for index, row in data.iterrows():

    if row["temperature"] > temperature_limit:
        issues.append(
            f"Warning: High temperature detected at time {row['time']}"
        )

    if row["voltage"] < voltage_limit:
        issues.append(
            f"Warning: Low voltage detected at time {row['time']}"
        )

    if row["signal_strength"] < signal_limit:
        issues.append(
            f"Warning: Weak signal detected at time {row['time']}"
        )

print("\nSystem Alerts:")

if len(issues) == 0:
    print("No issues detected. Systems operating normally.")
else:
    for issue in issues:
        print(issue)
