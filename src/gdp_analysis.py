# ==========================================
# KENYA ECONOMIC INTELLIGENCE SYSTEM
# Project: GDP Growth Analysis (2010-2025)
# Author: Castro Andere
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Locate project directory
BASE_DIR = Path(__file__).resolve().parents[1]

DATA_FILE = BASE_DIR / "data" / "raw" / "kenya_gdp-growth_2010_2025.csv"

OUTPUT_DIR = BASE_DIR / "visualizations"
OUTPUT_DIR.mkdir(exist_ok=True)

# 2. Load economic dataset
df = pd.read_csv(DATA_FILE)

# 3. Display dataset
print("\nKENYA GDP GROWTH DATA")
print(df.to_string(index=False))

# 4. Calculate economic statistics
growth = df["GDP_Growth_Percent"]

print("\nECONOMIC PERFORMANCE SUMMARY")

print(f"Average GDP Growth: {growth.mean():.2f}%")
print(f"Median GDP Growth: {growth.median():.2f}%")
print(f"Highest GDP Growth: {growth.max():.2f}%")
print(f"Lowest GDP Growth: {growth.min():.2f}%")
print(f"Standard Deviation: {growth.std():.2f}%")

# 5. Identify strongest and weakest years
highest = df.loc[growth.idxmax()]
lowest = df.loc[growth.idxmin()]

print("\nSTRONGEST ECONOMIC PERFORMANCE")
print(highest.to_string())

print("\nWEAKEST ECONOMIC PERFORMANCE")
print(lowest.to_string())

# 6. Compare economic periods
pre_covid = df[df["Year"] <= 2019]["GDP_Growth_Percent"].mean()

post_covid = df[
    (df["Year"] >= 2021) & (df["Year"] <= 2025)
]["GDP_Growth_Percent"].mean()

print("\nPERIOD COMPARISON")
print(f"Pre-pandemic average: {pre_covid:.2f}%")
print(f"2021-2025 average: {post_covid:.2f}%")

# 7. Generate GDP growth graph
plt.figure(figsize=(12, 6))

plt.plot(
    df["Year"],
    growth,
    marker="o",
    linewidth=2,
    label="GDP Growth"
)

plt.axhline(
    y=0,
    linestyle="--",
    label="Zero Growth"
)

plt.title("Kenya GDP Growth Rate (2010-2025)")
plt.xlabel("Year")
plt.ylabel("GDP Growth (%)")

plt.xticks(df["Year"], rotation=45)
plt.grid(True)
plt.legend()
plt.tight_layout()

# 8. Save graph
graph_path = OUTPUT_DIR / "kenya_gdp_growth.png"

plt.savefig(graph_path, dpi=300)
plt.show()

print(f"\nGraph saved successfully: {graph_path}")

print("\nGDP ANALYSIS COMPLETED.")