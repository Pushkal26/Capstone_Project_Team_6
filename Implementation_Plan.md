# Airline Delay Intelligence Platform — Implementation Plan

## Problem Statement
Analyze causes of flight delays and airport performance using U.S. DOT monthly
airline operational statistics (airport x carrier x month granularity).

## Dataset Snapshot
- File: `Airline_Delay_Cause.csv` (428,331 rows, ~72 MB)
- Grain: one row per (year, month, carrier, airport)
- Coverage: 2003–2026 (2026 partial year)
- Columns: see `Download_Column_Definitions.xlsx` — volumes (arr_flights,
  arr_cancelled, arr_diverted), delay indicator (arr_del15), delay minutes
  (arr_delay + 5 cause breakdowns), delay counts (carrier_ct, weather_ct,
  nas_ct, security_ct, late_aircraft_ct)

## Folder Structure
```
data/          cleaned/processed datasets (parquet/csv)
scripts/        python scripts for cleaning, EDA, stats
visuals/        exported chart images
reports/        Data Quality Report, EDA Report, Business Recommendations
dashboard/      interactive dashboard app (Plotly Dash / Streamlit)
presentation/   final slide deck + generation script
```

## Phases

### Phase 0 — Setup
- Confirm libraries available (pandas, numpy, matplotlib, seaborn, plotly,
  scipy, statsmodels, dash/streamlit, python-pptx)
- Load dataset, sanity-check schema against column definitions

### Phase 1 — Data Quality Report
- Missingness audit per column, duplicate row check
- Logical consistency checks (e.g., sum of cause counts ≈ arr_del15,
  sum of cause delay minutes ≈ arr_delay, arr_flights >= arr_del15 + cancelled + diverted)
- Outlier/negative value scan
- Output: `reports/Data_Quality_Report.md` (+ supporting stats)

### Phase 2 — Data Cleaning
- Handle missing values (row-level nulls typically mean 0 delays — verify)
- Fix dtypes, trim whitespace in text fields, standardize airport/carrier names
- Engineer features: delay_rate, cancellation_rate, diversion_rate,
  season, primary_delay_cause, on_time flag
- Output: `data/cleaned_delay_data.parquet`

### Phase 3 — Exploratory Data Analysis (10+ visualizations)
- Delay cause breakdown (overall + by year)
- Monthly/seasonal trend of delays
- Top/bottom airlines by delay rate
- Top/bottom airports by delay & cancellation rate
- Year-over-year trend of total flights vs delay rate
- Correlation heatmap of delay causes
- Distribution of arrival delay minutes
- Cancellation rate trends
- Carrier vs NAS vs Weather delay share over time
- Airport heatmap (geography or table) of delay rate
- Output: `reports/EDA_Report.md`, charts in `visuals/`

### Phase 4 — Statistical Analysis
- ANOVA: delay rate differs across carriers / airports
- Correlation tests between flight volume and delay rate
- Chi-square: delay cause distribution across seasons
- Trend/regression: is delay rate improving or worsening over years
- Output: appended to EDA report or separate `reports/Statistical_Analysis.md`

### Phase 5 — Interactive Dashboard
- Filters: Year, Month, Airline, Airport, Delay Cause
- KPIs: Total Flights, Delay Rate, Avg Delay (min), Cancellation Rate
- Charts: cause breakdown, monthly trend, airport heatmap, airline ranking
- Tool: Plotly Dash (or Streamlit) — decide in Phase 5 kickoff
- Output: `dashboard/app.py`

### Phase 6 — Business Recommendations
- Synthesize findings into actionable recommendations for airlines, airports,
  operations/regulators
- Output: `reports/Business_Recommendations.md`

### Phase 7 — Final Presentation
- Update `generate_presentation.py` (or rebuild) with real findings, charts,
  dashboard screenshots, recommendations
- Output: `presentation/Airline_Delay_Final.pptx`

## Working Agreement
- Work proceeds phase by phase; each phase's tasks are tracked in
  `Checklist.md` and checked off as completed.
- Re-verify plan/checklist alignment after each phase in case scope shifts.
