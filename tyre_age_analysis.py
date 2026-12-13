
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# PROJECT 02: F1 TYRE DEGRADATION ANALYSIS
# 2024 Bahrain Grand Prix
# ==========================================

# Load cleaned tyre-lap data
df = pd.read_csv("data/cleaned_tyre_laps.csv")

# Remove first lap of each tyre stint
df = df[df["tyre_age"] > 0]

# Calculate median, mean and sample count
analysis = df.groupby(
    ["compound", "tyre_age"]
)["lap_duration"].agg(
    median_time="median",
    average_time="mean",
    lap_count="count"
).reset_index()

# Keep groups with at least 5 observations
analysis = analysis[
    analysis["lap_count"] >= 5
]

# Create figure with two charts
fig, (ax1, ax2) = plt.subplots(
    2, 1,
    figsize=(12, 9),
    sharex=True
)

# Plot each tyre compound
for compound in analysis["compound"].unique():

    data = analysis[
        analysis["compound"] == compound
    ]

    # Median lap time
    ax1.plot(
        data["tyre_age"],
        data["median_time"],
        marker="o",
        markersize=5,
        label=compound
    )

    # Number of observations
    ax2.plot(
        data["tyre_age"],
        data["lap_count"],
        marker="o",
        markersize=5,
        label=compound
    )

# First chart formatting
ax1.set_title(
    "2024 Bahrain GP: Tyre Age vs Median Lap Time",
    fontsize=15
)

ax1.set_ylabel("Median Lap Time (Seconds)")
ax1.legend(title="Tyre Compound")
ax1.grid(alpha=0.25)

# Second chart formatting
ax2.set_title("Number of Observations")
ax2.set_xlabel("Tyre Age (Laps)")
ax2.set_ylabel("Number of Laps")
ax2.grid(alpha=0.25)

plt.tight_layout()

# Save final graph
plt.savefig(
    "data/tyre_degradation_final.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Final tyre degradation analysis saved successfully!")
print("Output: data/tyre_degradation_final.png")
