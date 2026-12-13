import requests
import pandas as pd
import os

# Bahrain GP session
session_key = 9472

# Create data folder
os.makedirs("data", exist_ok=True)

# Download tyre stint information
url = "https://api.openf1.org/v1/stints"

response = requests.get(
    url,
    params={"session_key": session_key},
    timeout=60
)

response.raise_for_status()

stints = pd.DataFrame(response.json())

# Save CSV
stints.to_csv("data/bahrain_2024_stints.csv", index=False)

# Calculate stint length
stints["stint_length"] = (
    stints["lap_end"] - stints["lap_start"] + 1
)

print("TYRE DATA DOWNLOADED!")
print("Total stints:", len(stints))

print("\nTyre compound counts:")
print(stints["compound"].value_counts())

print("\nAverage stint length:")
print(stints.groupby("compound")["stint_length"].mean())

print("\nSaved: data/bahrain_2024_stints.csv")