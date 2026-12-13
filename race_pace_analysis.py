import pandas as pd

# Load race data
df = pd.read_csv("data/bahrain_2024_laps.csv")

# Remove missing lap times
df = df.dropna(subset=["lap_duration"])

# Remove pit-out laps
df = df[df["is_pit_out_lap"] == False]

# Calculate average lap time for each driver
pace = df.groupby(
    ["name_acronym", "full_name"]
)["lap_duration"].agg(
    ["mean", "median", "count", "std"]
).reset_index()

# Sort by average lap time
pace = pace.sort_values("mean")

# Display results
print("\n2024 BAHRAIN GP - AVERAGE RACE PACE")
print("=" * 65)

print(pace.to_string(index=False))

# Save results
pace.to_csv("data/driver_race_pace.csv", index=False)

print("\nAnalysis saved successfully!")