
import pandas as pd
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
DATA = PROJECT / "data" / "processed"
REPORTS = PROJECT / "reports"

df = pd.read_csv(DATA / "railvision_final_station_priority_model.csv")

# Rank stations by maintenance review priority
priority = df.sort_values("priority_score", ascending=False).copy()

# Save station priority ranking
output = REPORTS / "station_priority_analysis.csv"
priority.to_csv(output, index=False)

print("RAILVISION STATION PRIORITY ANALYSIS")
print("------------------------------------")
print("Stations analysed:", len(priority))

print("\nPriority category distribution:")
print(priority["priority_category"].value_counts())

print("\nTop 10 stations:")
print(priority[["station_complex", "priority_score", "priority_category"]].head(10).to_string(index=False))

print("\nReport saved:", output)
