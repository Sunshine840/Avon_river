
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np

DATA_FILE = "Data_Set_Assignmnet_1-V0.1_20426.xlsx" # Avon River water quality and fish population data (Oct-Dec 2023)

# ---- Load and clean Sanitization ----
raw = pd.read_excel(DATA_FILE, sheet_name="Sheet1", header=1)

wq = raw.iloc[:, 0:5].copy()
wq.columns = ["Site", "Date", "Temp", "pH", "DO"]
wq["pH"] = wq["pH"].fillna(wq["pH"].mean())  # impute the single missing pH value

fish = raw.iloc[:, 6:11].copy()
fish.columns = ["Site", "Date", "Species", "Count", "AvgSize"]
fish["Species"] = fish["Species"].fillna("Unknown")  # flag the missing species label

colors = {"AV-1": "#1f77b4", "AV-2": "#2ca02c", "AV-3": "#d62728"}
labels = {"AV-1": "AV-1 (Upper Reach)", "AV-2": "AV-2 (Mid Reach)", "AV-3": "AV-3 (Lower/Urban)"}

# ---- Figure 1: Dissolved Oxygen over time ----
fig, ax = plt.subplots(figsize=(10, 6))
for site in ["AV-1", "AV-2", "AV-3"]:
    d = wq[wq.Site == site].sort_values("Date")
    ax.plot(d["Date"], d["DO"], marker="o", label=labels[site], color=colors[site])
ax.axhline(7.0, color="orange", linestyle="--", label="Warning threshold (7.0 mg/L)")
ax.axhline(6.0, color="red", linestyle=":", label="Critical threshold (6.0 mg/L)")
minrow = wq.loc[wq["DO"].idxmin()]
ax.annotate(f"Min: {minrow['DO']} mg/L\n({minrow['Site']})", xy=(minrow["Date"], minrow["DO"]),
             xytext=(10, -25), textcoords="offset points", color="red", fontsize=9,
             arrowprops=dict(arrowstyle="->", color="red"))
ax.set_title("Figure 1: Dissolved Oxygen Levels Across Three Avon River Monitoring Sites\n(October - December 2023)")
ax.set_xlabel("Date (Oct - Dec 2023)")
ax.set_ylabel("Dissolved Oxygen (mg/L)")
ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))
ax.xaxis.set_major_locator(mdates.AutoDateLocator())
ax.legend(fontsize=8)
plt.tight_layout()
plt.savefig("fig1_do_timeseries.png", dpi=150)
plt.close()

# ---- Figure 2: Average fish count by species and site ----
pivot = fish[fish.Species != "Unknown"].groupby(["Site", "Species"])["Count"].mean().unstack()
species_order = ["Brown Trout", "Inanga", "Longfin Eel", "Shortfin Eel"]
pivot = pivot[species_order]
sites = ["AV-1", "AV-2", "AV-3"]
x = np.arange(len(sites))
width = 0.2
sp_colors = {"Brown Trout": "#1f77b4", "Inanga": "#2ca02c", "Longfin Eel": "#9467bd", "Shortfin Eel": "#ff7f0e"}

fig, ax = plt.subplots(figsize=(10, 6))
for i, sp in enumerate(species_order):
    vals = pivot.loc[sites, sp].values
    bars = ax.bar(x + (i - 1.5) * width, vals, width, label=sp, color=sp_colors[sp])
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.3, f"{v:.1f}", ha="center", fontsize=8)
ax.set_xticks(x)
ax.set_xticklabels([labels[s] for s in sites])
ax.set_ylabel("Average Count per Observation")
ax.set_title("Figure 2: Average Fish Count by Species Across Three Avon River Sites\n(October - December 2023)")
ax.legend(fontsize=8)
plt.tight_layout()
plt.savefig("fig2_fish_count.png", dpi=150)
plt.close()

# ---- Figure 3: Correlation matrix heatmap ----
merged = pd.merge(wq, fish, on=["Site", "Date"])
corr_vars = merged[["Temp", "pH", "DO", "Count", "AvgSize"]].rename(
    columns={"Temp": "Temperature", "DO": "Dissolved Oxygen", "Count": "Fish Count", "AvgSize": "Avg Fish Size"})
corr = corr_vars.corr()

fig, ax = plt.subplots(figsize=(7, 6))
im = ax.imshow(corr, cmap="RdBu_r", vmin=-1, vmax=1)
ax.set_xticks(range(len(corr.columns)))
ax.set_yticks(range(len(corr.columns)))
ax.set_xticklabels(corr.columns, rotation=45, ha="right")
ax.set_yticklabels(corr.columns)
for i in range(len(corr.columns)):
    for j in range(len(corr.columns)):
        ax.text(j, i, f"{corr.iloc[i, j]:.2f}", ha="center", va="center",
                color="white" if abs(corr.iloc[i, j]) > 0.5 else "black", fontsize=9)
ax.set_title("Figure 3: Correlation Matrix of Water Quality and Fish Population Variables\n(Avon River, October - December 2023)")
fig.colorbar(im, ax=ax, label="Pearson r")
plt.tight_layout()
plt.savefig("fig3_correlation_matrix.png", dpi=150)
plt.close()

# ---- Figure 4: Temperature over time by site ----
fig, ax = plt.subplots(figsize=(10, 6))
for site in ["AV-1", "AV-2", "AV-3"]:
    d = wq[wq.Site == site].sort_values("Date")
    ax.plot(d["Date"], d["Temp"], marker="o", label=labels[site], color=colors[site])
ax.axhline(18, color="orange", linestyle="--", label="Brown Trout stress threshold (~18°C)")
maxrow = wq.loc[wq["Temp"].idxmax()]
ax.annotate(f"Max: {maxrow['Temp']}°C\n({maxrow['Site']})", xy=(maxrow["Date"], maxrow["Temp"]),
             xytext=(10, 10), textcoords="offset points", color="red", fontsize=9,
             arrowprops=dict(arrowstyle="->", color="red"))
ax.set_title("Figure 4: Water Temperature Across Three Avon River Monitoring Sites\n(October - December 2023)")
ax.set_xlabel("Date (Oct - Dec 2023)")
ax.set_ylabel("Temperature (°C)")
ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))
ax.xaxis.set_major_locator(mdates.AutoDateLocator())
ax.legend(fontsize=8)
plt.tight_layout()
plt.savefig("fig4_temperature_timeseries.png", dpi=150)
plt.close()

# ---- Print key statistics referenced in the report ----
print("=== Summary statistics by site ===")
print(wq.groupby("Site")[["Temp", "pH", "DO"]].agg(["mean", "min", "max"]).round(2))
print("\n=== Average fish count by site and species ===")
print(fish.groupby(["Site", "Species"])["Count"].mean().round(1))
print("\n=== Average size by species ===")
print(fish.groupby("Species")["AvgSize"].mean().round(2))
print("\n=== Correlation matrix ===")
print(corr.round(3))
print("\nAll four figures saved as PNG files in the current directory.")