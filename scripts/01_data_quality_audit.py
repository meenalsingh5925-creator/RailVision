
import pandas as pd
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
DATA_FOLDER = PROJECT / "data" / "processed"
REPORT_FOLDER = PROJECT / "reports" / "quality_report"

REPORT_FOLDER.mkdir(parents=True, exist_ok=True)

files = list(DATA_FOLDER.glob("*.csv"))
results = []

for file in files:
    try:
        df = pd.read_csv(file)

        results.append({
            "dataset": file.name,
            "rows": len(df),
            "columns": len(df.columns),
            "missing_values": int(df.isna().sum().sum()),
            "duplicate_rows": int(df.duplicated().sum()),
            "file_size_kb": round(file.stat().st_size / 1024, 2),
            "status": "SUCCESS"
        })

    except Exception as error:
        results.append({
            "dataset": file.name,
            "rows": 0,
            "columns": 0,
            "missing_values": 0,
            "duplicate_rows": 0,
            "file_size_kb": 0,
            "status": f"ERROR: {error}"
        })

report = pd.DataFrame(results)

output = REPORT_FOLDER / "project_data_quality_audit.csv"
report.to_csv(output, index=False)

print("RAILVISION DATA QUALITY AUDIT")
print("--------------------------------")
print(report.to_string(index=False))
print(f"\nAudit saved to: {output}")
