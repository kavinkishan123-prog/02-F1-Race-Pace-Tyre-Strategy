import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/cleaned_tyre_laps.csv")

# Keep plausible lap times for exploratory analysis
df = df[
    (df["lap_duration"] >= 94) &
    (df["lap_duration"] <= 99)
].copy()

# Calculate average lap time by tyre age
analysis = df.groupby(
    ["compound", "tyre_age"]
)["lap_duration"].agg(
    ["mean", "count"]
).reset_index()

print("\nFILTERED TYRE ANALYSIS")
print(analysis.to_string(index=False))

# Create graph
plt.figure(figsize=(11, 6))

for compound in analysis["compound"].unique():
    data = analysis[analysis["compound"] == compound]

    plt.plot(
        data["tyre_age"],
        data["mean"],
        marker="o",
        label=compound
    )

plt.title("Bahrain GP - Exploratory Tyre Age Analysis")
plt.xlabel("Tyre Age (Laps)")
plt.ylabel("Average Lap Time (Seconds)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig("data/filtered_tyre_age_analysis.png", dpi=300)
plt.show()