import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data/processed"
OUT = ROOT / "reports"

df = pd.read_csv(DATA / "railvision_capacity_scenario_summary.csv")

print("RAILVISION CAPACITY AND DEMAND SCENARIOS")
print(df.to_string(index=False))

df.to_csv(OUT / "capacity_scenario_analysis.csv", index=False)
print("Scenario analysis report generated.")\n