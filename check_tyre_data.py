
import pandas as pd

df = pd.read_csv("data/cleaned_tyre_laps.csv")

# Find unusually slow laps at the beginning of a tyre stint
slow_laps = df[
    (df["tyre_age"] <= 1) &
    (df["lap_duration"] > 100)
]

print("\nUnusually slow early-stint laps:\n")

print(
    slow_laps[
        ["full_name", "compound", "lap_number",
         "tyre_age", "lap_duration"]
    ].to_string(index=False)
)

print("\nTotal unusual laps:", len(slow_laps))
