import pandas as pd

DATA_FILE = "Data_Set_Assignmnet_1-V0.1_20426.xlsx"

raw = pd.read_excel(DATA_FILE, sheet_name="Sheet1", header=1)

#Water Quality Table
wq = raw.iloc[:, 0:5].copy()
wq.columns = ["Site", "Date", "Temp", "pH", "DO"]

#fish table
fish = raw.iloc[:, 6:11].copy()
fish.columns = ["Site", "Date", "Species", "Count", "AvgSize"]


# Fixing Data Types
wq["Date"] = pd.to_datetime(wq["Date"])
fish["Date"] = pd.to_datetime(fish["Date"])

#Handling Missing Values
wq["pH"] = wq["pH"].fillna(wq["pH"].mean())
#Species column in fish table has one missing value, we can impute it as "Unknown"
fish["Species"] = fish["Species"].fillna("Unknown")

print("Missing values in Water Quality:\n", wq.isnull().sum())
print("\nMissing values in Fish Data:\n", fish.isnull().sum())

#Save Clean Data
wq.to_csv("water_quality_clean.csv", index=False)
fish.to_csv("fish_data_clean.csv", index=False)