import requests
import pandas as pd
import os

# Create data folder
os.makedirs("data", exist_ok=True)

BASE_URL = "https://api.openf1.org/v1"

# Bahrain 2024 Race
session_key = 9472

print("Downloading driver information...")

drivers_response = requests.get(
    f"{BASE_URL}/drivers",
    params={"session_key": session_key},
    timeout=30
)
drivers_response.raise_for_status()

drivers = pd.DataFrame(drivers_response.json())

print("Downloading lap data...")

laps_response = requests.get(
    f"{BASE_URL}/laps",
    params={"session_key": session_key},
    timeout=60
)
laps_response.raise_for_status()

laps = pd.DataFrame(laps_response.json())

# Add driver names to lap data
race_data = laps.merge(
    drivers[["driver_number", "name_acronym", "full_name"]],
    on="driver_number",
    how="left"
)

# Save datasets
drivers.to_csv("data/drivers.csv", index=False)
race_data.to_csv("data/bahrain_2024_laps.csv", index=False)

print("\nDOWNLOAD COMPLETE!")
print("Total lap records:", len(race_data))
print("Unique drivers:", race_data["driver_number"].nunique())
print("\nFirst five records:")
print(race_data[["name_acronym", "lap_number", "lap_duration"]].head())

print("\nFiles saved inside the data folder.")