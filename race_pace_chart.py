import pandas as pd
import matplotlib.pyplot as plt

# Load race data
df = pd.read_csv("data/bahrain_2024_laps.csv")

# Calculate average lap time
pace = df.groupby("name_acronym")["lap_duration"].mean()

# Calculate gap from the fastest driver
pace_gap = pace - pace.min()

# Sort drivers
pace_gap = pace_gap.sort_values(ascending=False)

# Create graph
plt.figure(figsize=(12, 8))

pace_gap.plot(kind="barh")

plt.title("2024 Bahrain GP - Average Race Pace Gap")
plt.xlabel("Seconds slower than fastest average")
plt.ylabel("Driver")

plt.tight_layout()

plt.savefig("data/average_race_pace_gap.png", dpi=300)

plt.show()