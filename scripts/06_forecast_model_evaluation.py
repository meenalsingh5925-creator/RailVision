import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data/processed"
OUT = ROOT / "reports"

df = pd.read_csv(DATA / "railvision_baseline_forecast_metrics.csv")

print("RAILVISION FORECAST MODEL EVALUATION")
print(df.to_string(index=False))

df.to_csv(OUT / "forecast_model_evaluation.csv", index=False)
print("Forecast evaluation report generated.")\n