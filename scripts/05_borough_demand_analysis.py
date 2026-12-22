import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data/processed"
OUT = ROOT / "reports"

df = pd.read_csv(DATA / "railvision_ridership_cleaned.csv")

borough = (
    df.groupby("borough", as_index=False)
      .agg(
          total_ridership=("ridership", "sum"),
          average_ridership=("ridership", "mean"),
          station_month_records=("ridership", "size")
      )
      .sort_values("total_ridership", ascending=False)
)

borough.to_csv(OUT / "borough_demand_analysis.csv", index=False)

print("BOROUGH DEMAND ANALYSIS")
print(borough.to_string(index=False))\n