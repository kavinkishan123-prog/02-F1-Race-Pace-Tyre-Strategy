# ==========================================
# PROJECT 02: F1 RACE PACE & TYRE STRATEGY
# Event: 2024 Bahrain Grand Prix
# Author: Kavin Kishan
# ==========================================

import fastf1
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("F1 Race Analysis Project")
print("========================")
print("FastF1 version:", fastf1.__version__)
print("Pandas version:", pd.__version__)
print("Libraries imported successfully!")# Step 10: Load Bahrain Grand Prix race data

print("\nLoading 2024 Bahrain Grand Prix...")

# Configure FastF1 cache
import os

os.makedirs("fastf1_cache", exist_ok=True)
fastf1.Cache.configure(cache_dir="fastf1_cache")

# Select the race session
session = fastf1.get_session(2024, "Bahrain", "R")

# Load race data
session.load()

print("\nRace data loaded successfully!")

# Display available drivers
print("\nDrivers:")
print(session.drivers)