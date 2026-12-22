import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data/processed"
OUT = ROOT / "reports"

df = pd.read_csv(DATA / "equipment_type_performance.csv")

print("RAILVISION INFRASTRUCTURE ANALYSIS")
print(df.to_string(index=False))

df.to_csv(OUT / "infrastructure_analysis_summary.csv", index=False)
print("Infrastructure report generated.")\n