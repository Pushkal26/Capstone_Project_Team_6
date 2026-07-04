"""
Phase 2 - Data Cleaning
Cleans Airline_Delay_Cause.csv per findings in reports/Data_Quality_Report.md
and writes data/cleaned_delay_data.parquet with engineered features.
"""
import pandas as pd
import numpy as np

CSV_PATH = "Airline_Delay_Cause.csv"
OUT_PATH = "data/cleaned_delay_data.parquet"

COUNT_COLS = ["carrier_ct", "weather_ct", "nas_ct", "security_ct", "late_aircraft_ct"]
DELAY_COLS = ["carrier_delay", "weather_delay", "nas_delay", "security_delay", "late_aircraft_delay"]
NUMERIC_COLS = ["arr_flights", "arr_del15"] + COUNT_COLS + ["arr_cancelled", "arr_diverted", "arr_delay"] + DELAY_COLS

df = pd.read_csv(CSV_PATH)
n_before = len(df)

# 1. Drop rows with no reported metrics at all (0.155% of data, uninformative)
df = df.dropna(subset=NUMERIC_COLS, how="all").copy()

# 2. Clip tiny negative rounding artifacts to 0
for col in NUMERIC_COLS:
    neg = df[col] < 0
    if neg.any():
        df.loc[neg, col] = 0

# 3. dtypes
df["year"] = df["year"].astype(int)
df["month"] = df["month"].astype(int)
df["carrier"] = df["carrier"].astype("category")
df["airport"] = df["airport"].astype("category")

# 4. Canonical names: map each code to its most recent (latest year/month) name
def canonical_name_map(df, code_col, name_col):
    ordered = df.sort_values(["year", "month"])
    return ordered.groupby(code_col, observed=True)[name_col].last().to_dict()

carrier_name_map = canonical_name_map(df, "carrier", "carrier_name")
airport_name_map = canonical_name_map(df, "airport", "airport_name")
df["carrier_name_canonical"] = df["carrier"].map(carrier_name_map)
df["airport_name_canonical"] = df["airport"].map(airport_name_map)

# 5. Feature engineering
df["delay_rate"] = np.where(df["arr_flights"] > 0, df["arr_del15"] / df["arr_flights"], np.nan)
df["cancellation_rate"] = np.where(df["arr_flights"] > 0, df["arr_cancelled"] / df["arr_flights"], np.nan)
df["diversion_rate"] = np.where(df["arr_flights"] > 0, df["arr_diverted"] / df["arr_flights"], np.nan)

season_map = {12: "Winter", 1: "Winter", 2: "Winter",
              3: "Spring", 4: "Spring", 5: "Spring",
              6: "Summer", 7: "Summer", 8: "Summer",
              9: "Fall", 10: "Fall", 11: "Fall"}
df["season"] = df["month"].map(season_map).astype("category")

cause_cols_for_primary = COUNT_COLS
df["primary_delay_cause"] = df[cause_cols_for_primary].idxmax(axis=1).where(
    df[cause_cols_for_primary].sum(axis=1) > 0, other=np.nan
)
df["primary_delay_cause"] = df["primary_delay_cause"].str.replace("_ct", "", regex=False)

df["avg_delay_per_flight"] = np.where(df["arr_del15"] > 0, df["arr_delay"] / df["arr_del15"], np.nan)

df.to_parquet(OUT_PATH, index=False)

print(f"Rows before: {n_before:,}  after: {len(df):,}")
print(f"Saved cleaned dataset to {OUT_PATH}")
print(df[["year","month","carrier","airport","delay_rate","cancellation_rate","season","primary_delay_cause"]].head())
