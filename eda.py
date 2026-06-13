
# Exploratory Data Analysis (EDA) for Avon River Water Quality and Fish Population

import pandas as pd

wq = pd.read_csv("water_quality_clean.csv")
fish = pd.read_csv("fish_data_clean.csv")

wq["Date"] = pd.to_datetime(wq["Date"])
fish["Date"] = pd.to_datetime(fish["Date"])

#Water Quality Overview
print("\n=== WATER QUALITY SUMMARY ===")
print(wq.groupby("Site")[["Temp", "pH", "DO"]].agg(["mean", "min", "max"]).round(2))
#Fish Population Overview
print("\n=== FISH SUMMARY ===")
print(fish.groupby(["Site", "Species"])["Count"].mean().round(2))

#Temperature trend insight
print("\nAvg Temperature by Site:")
print(wq.groupby("Site")["Temp"].mean().round(2))

#Dissolved Oxygen insight
print("\nAvg Dissolved Oxygen by Site:")
print(wq.groupby("Site")["DO"].mean().round(2))

#Fish Distribution Insight
print("\nTotal fish count by species:")
print(fish.groupby("Species")["Count"].sum().sort_values(ascending=False))

#Time-Based Pattern Check
do_trend = wq.groupby("Date")["DO"].mean()
print("\nDissolved Oxygen Trend Sample:")
print(do_trend.head())

#Temperature over timeTemperature over timev
temp_trend = wq.groupby("Date")["Temp"].mean()
print("\nTemperature Trend Sample:")
print(temp_trend.head())

#Correlation Analysis
merged = pd.merge(wq, fish, on=["Site", "Date"])
corr = merged[["Temp", "pH", "DO", "Count", "AvgSize"]].corr()

print("\n=== CORRELATION MATRIX ===")
print(corr.round(2))

#Exporting data for BI
merged.to_csv("bi_ready_dataset.csv", index=False)