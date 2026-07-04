"""
Phase 1 - Data Quality Report
Audits Airline_Delay_Cause.csv for missingness, duplicates, and logical
consistency, and writes findings to reports/Data_Quality_Report.md
"""
import pandas as pd
import numpy as np

CSV_PATH = "Airline_Delay_Cause.csv"
REPORT_PATH = "reports/Data_Quality_Report.md"

COUNT_COLS = ["carrier_ct", "weather_ct", "nas_ct", "security_ct", "late_aircraft_ct"]
DELAY_COLS = ["carrier_delay", "weather_delay", "nas_delay", "security_delay", "late_aircraft_delay"]
NUMERIC_COLS = ["arr_flights", "arr_del15"] + COUNT_COLS + ["arr_cancelled", "arr_diverted", "arr_delay"] + DELAY_COLS

df = pd.read_csv(CSV_PATH)
n_rows, n_cols = df.shape

lines = []
lines.append("# Data Quality Report — Airline_Delay_Cause.csv\n")
lines.append(f"- Rows: {n_rows:,}\n- Columns: {n_cols}\n")
lines.append(f"- Year range: {df['year'].min()}–{df['year'].max()}\n")
lines.append(f"- Unique carriers: {df['carrier'].nunique()}\n- Unique airports: {df['airport'].nunique()}\n")

# --- Missingness ---
lines.append("\n## Missing Values\n")
miss = df.isna().sum()
miss_pct = (miss / n_rows * 100).round(3)
miss_tbl = pd.DataFrame({"missing_count": miss, "missing_pct": miss_pct})
miss_tbl = miss_tbl[miss_tbl["missing_count"] > 0]
if miss_tbl.empty:
    lines.append("No missing values in any column.\n")
else:
    lines.append("| Column | Missing Count | Missing % |\n|---|---|---|\n")
    for col, row in miss_tbl.iterrows():
        lines.append(f"| {col} | {int(row['missing_count']):,} | {row['missing_pct']}% |\n")

# --- Duplicates ---
lines.append("\n## Duplicate Rows\n")
key_cols = ["year", "month", "carrier", "airport"]
dup_key = df.duplicated(subset=key_cols).sum()
dup_full = df.duplicated().sum()
lines.append(f"- Fully duplicated rows: {dup_full:,}\n")
lines.append(f"- Duplicate (year, month, carrier, airport) keys: {dup_key:,}\n")

# --- Negative value scan ---
lines.append("\n## Negative Value Scan (should be 0 for all except arr_delay)\n")
lines.append("| Column | Negative Count |\n|---|---|\n")
for col in NUMERIC_COLS:
    neg = (df[col] < 0).sum()
    lines.append(f"| {col} | {neg:,} |\n")

# --- Consistency: cause counts vs arr_del15 ---
lines.append("\n## Consistency: sum(cause counts) vs arr_del15\n")
mask = df[COUNT_COLS + ["arr_del15"]].notna().all(axis=1)
sub = df.loc[mask]
diff = (sub[COUNT_COLS].sum(axis=1) - sub["arr_del15"]).abs()
lines.append(f"- Rows compared: {mask.sum():,}\n")
lines.append(f"- Rows with |diff| > 1: {(diff > 1).sum():,} ({(diff > 1).mean()*100:.2f}%)\n")
lines.append(f"- Max abs diff: {diff.max():.2f}\n- Mean abs diff: {diff.mean():.4f}\n")

# --- Consistency: cause delay minutes vs arr_delay ---
lines.append("\n## Consistency: sum(cause delay minutes) vs arr_delay\n")
mask2 = df[DELAY_COLS + ["arr_delay"]].notna().all(axis=1)
sub2 = df.loc[mask2]
diff2 = (sub2[DELAY_COLS].sum(axis=1) - sub2["arr_delay"]).abs()
lines.append(f"- Rows compared: {mask2.sum():,}\n")
lines.append(f"- Rows with |diff| > 1: {(diff2 > 1).sum():,} ({(diff2 > 1).mean()*100:.2f}%)\n")
lines.append(f"- Max abs diff: {diff2.max():.2f}\n- Mean abs diff: {diff2.mean():.4f}\n")

# --- Consistency: arr_flights >= arr_del15 + cancelled + diverted ---
lines.append("\n## Consistency: arr_flights >= arr_del15 + arr_cancelled + arr_diverted\n")
mask3 = df[["arr_flights", "arr_del15", "arr_cancelled", "arr_diverted"]].notna().all(axis=1)
sub3 = df.loc[mask3]
violation = sub3["arr_flights"] < (sub3["arr_del15"] + sub3["arr_cancelled"] + sub3["arr_diverted"])
lines.append(f"- Rows compared: {mask3.sum():,}\n")
lines.append(f"- Violations: {violation.sum():,} ({violation.mean()*100:.2f}%)\n")

# --- Rows where all metrics are missing (likely "no data reported") ---
lines.append("\n## Fully-Missing Metric Rows\n")
all_missing = df[NUMERIC_COLS].isna().all(axis=1).sum()
lines.append(f"- Rows with ALL numeric metrics missing: {all_missing:,}\n")

# --- dtype / text field summary ---
lines.append("\n## Text Field Sanity\n")
for col in ["carrier", "carrier_name", "airport", "airport_name"]:
    has_ws = df[col].astype(str).str.strip().ne(df[col].astype(str)).sum()
    lines.append(f"- `{col}`: {df[col].nunique()} unique values, {has_ws} with leading/trailing whitespace\n")

with open(REPORT_PATH, "w") as f:
    f.writelines(lines)

print(f"Report written to {REPORT_PATH}")
print("".join(lines))
