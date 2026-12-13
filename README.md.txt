# Project 02 — F1 Race Pace & Tyre Strategy Analysis

**Event:** 2024 Bahrain Grand Prix  
**Circuit:** Bahrain International Circuit, Sakhir  
**Data Source:** OpenF1 API  
**Programming Language:** Python

---

## 1. Project Overview

This project analyses Formula 1 race data from the 2024 Bahrain Grand Prix using Python.

The main objective is to explore driver race pace, tyre stint lengths and the relationship between tyre age and lap times.

The project demonstrates practical applications of data collection, data cleaning, exploratory data analysis and data visualisation in motorsport.

## 2. Project Objectives

- Analyse lap-time performance across drivers.
- Compare average race pace.
- Examine tyre compounds and stint lengths.
- Investigate lap-time variation with tyre age.
- Create visualisations to communicate findings.
- Develop practical motorsport data-analysis skills.

## 3. Tools & Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Requests
- OpenF1 API

## 4. Data Collection

Race session data was retrieved from the OpenF1 API.

**Event details:**
- Grand Prix: Bahrain
- Season: 2024
- Session: Race
- Circuit: Bahrain International Circuit
- Session key: 9472

The collected data includes:
- Driver information
- Lap times
- Sector times
- Pit-out lap indicators
- Tyre compounds
- Tyre stint information

## 5. Analysis Performed

### A. Driver Race Pace Analysis

Calculated average and median lap times for drivers after excluding pit-out laps.

### B. Race Pace Visualisation

Created a horizontal bar chart comparing each driver's average lap-time gap against the fastest driver in the analysed dataset.

### C. Tyre Stint Analysis

Examined available tyre compounds and stint lengths to explore race tyre usage.

### D. Tyre Age Analysis

Investigated the relationship between tyre age and lap times using median lap times.

The exploratory analysis:
- Excludes tyre-age-zero laps.
- Requires at least five observations for each tyre-age group.
- Displays the number of observations alongside median lap times.

## 6. Key Observations

- Driver lap times vary across the field.
- The available HARD and SOFT compound data shows different median lap-time patterns.
- HARD tyres have more observations at higher tyre ages in this dataset.
- The number of observations generally decreases as tyre age increases.
- The combined-driver analysis does not establish a controlled tyre-degradation rate.

## 7. Data Limitations

- The available OpenF1 stint records contained HARD and SOFT compound labels only.
- Driver differences, fuel loads, traffic and race conditions were not controlled.
- The first lap of each tyre stint was excluded from the exploratory tyre-age chart.
- A minimum of five observations was used, but this does not guarantee statistical reliability.
- Results should be interpreted as exploratory analysis rather than official engineering conclusions.

## 8. Future Improvements

- Analyse individual driver tyre degradation.
- Compare tyre performance across individual stints.
- Incorporate safety-car and pit-stop information.
- Investigate traffic and track-condition effects.
- Develop more advanced statistical models.
- Compare results with additional telemetry data.

## 9. Project Outputs

The project generates the following visualisations:

- `average_race_pace_gap.png` — Driver race pace comparison.
- `tyre_degradation_final.png` — Tyre age and median lap-time analysis.

## 10. Author

**Kavin Kishan S**

Business Analytics Student | Aspiring Motorsport Data Analyst

Interested in Formula 1 performance analysis, race strategy and motorsport engineering.