import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data/processed"
OUT = ROOT / "reports/executive_summary"
OUT.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA / "railvision_12_month_demand_forecast.csv")
df["forecast_month"] = pd.to_datetime(df["forecast_month"])
df = df.sort_values("forecast_month")

plt.figure(figsize=(12, 6))
plt.plot(df["forecast_month"], df["forecast_ridership"], marker="o")
plt.title("RailVision | 12-Month Passenger Demand Forecast")
plt.xlabel("Month")
plt.ylabel("Forecast Ridership")
plt.xticks(rotation=45)
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(OUT / "demand_forecast.png", dpi=200)
plt.close()

print("Forecast chart generated.")\n