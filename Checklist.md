# Capstone Checklist — Airline Delay Intelligence Platform

Legend: [ ] pending  [x] done  [~] in progress

## Phase 0 — Setup
- [x] Verify environment/libraries (pandas, numpy, matplotlib, seaborn, plotly, scipy, statsmodels, dash/streamlit, python-pptx) — dash not installed, using Streamlit instead
- [x] Load CSV, confirm schema matches column definitions
- [x] Confirm folder structure (data/, scripts/, visuals/, reports/, dashboard/, presentation/)

## Phase 1 — Data Quality Report
- [x] Missing value audit per column — 664 rows (0.155%) fully missing metrics
- [x] Duplicate row check — 0 duplicates
- [x] Consistency check: cause counts sum ≈ arr_del15 — 0.01% mismatch
- [x] Consistency check: cause delay minutes sum ≈ arr_delay — 0.02% mismatch
- [x] Consistency check: arr_flights >= arr_del15 + arr_cancelled + arr_diverted — 0 violations
- [x] Negative/outlier value scan — 3 rows negative in nas_ct/nas_delay
- [x] Code reuse check (carrier/airport codes mapping to multiple names)
- [x] Write `reports/Data_Quality_Report.md`

## Phase 2 — Data Cleaning
- [x] Decide & apply missing value handling rule — dropped 664 fully-null rows
- [x] Fix dtypes (year/month as int, category types for carrier/airport)
- [x] Standardize text fields — canonical carrier/airport name mapping (latest name per code)
- [x] Feature engineering: delay_rate, cancellation_rate, diversion_rate, season, primary_delay_cause, avg_delay_per_flight
- [x] Save `data/cleaned_delay_data.parquet` (427,666 rows)

## Phase 3 — EDA (10+ visualizations)
- [x] Delay cause breakdown (bar) — 01_delay_cause_breakdown.png
- [x] Monthly/seasonal delay trend (line) — 02_monthly_delay_trend.png
- [x] Top 10 airlines by delay rate (bar) — 03_top10_airlines_worst.png
- [x] Top 10 airlines most punctual (bar) — 04_top10_airlines_best.png
- [x] Top 10 airports by delay rate (bar) — 05_top10_airports_delay.png
- [x] Top 10 airports by cancellation rate (bar) — 06_top10_airports_cancellation.png
- [x] Yearly flight volume (bar) — 07_yearly_flight_volume.png
- [x] Yearly delay rate trend (line) — 08_yearly_delay_rate_trend.png (kept as two single-axis charts, not dual-axis, per dataviz best practice)
- [x] Correlation heatmap of delay causes — 09_delay_cause_correlation.png
- [x] Distribution of arrival delay minutes (histogram) — 10_arrival_delay_distribution.png
- [x] Delay cause share over time (100% stacked bar) — 11_delay_cause_share_over_time.png
- [x] Write `reports/EDA_Report.md`

## Phase 4 — Statistical Analysis
- [x] ANOVA — delay rate across carriers (F=623.9, p<0.001, significant)
- [x] ANOVA — delay rate across airports (F=47.7, p<0.001, significant)
- [x] Correlation test — flight volume vs delay rate (r=0.052, p<0.001, weak but significant)
- [x] Chi-square — delay cause distribution across seasons (chi2=59144, p<0.001, significant)
- [x] Trend/regression — delay rate over years (no significant trend, slope ~ -0.03 to -0.09 pts/yr)
- [x] Write `reports/Statistical_Analysis.md`

## Phase 5 — Interactive Dashboard
- [x] Choose tool — Streamlit (dash not installed in environment)
- [x] Build filters: Year range, Month, Airline, Airport, Delay Cause
- [x] Build KPI cards: Total Flights, Delay Rate, Avg Delay Duration, Cancellation Rate
- [x] Build charts: cause breakdown, monthly trend, airline ranking, airport ranking, yearly trend
- [x] Smoke-tested app boots and serves HTTP 200 with no errors
- [~] Manual interactive walkthrough in browser — user to confirm via `streamlit run dashboard/app.py`
- [x] Save `dashboard/app.py`

## Phase 6 — Business Recommendations
- [x] Draft recommendations for airlines
- [x] Draft recommendations for airports
- [x] Draft recommendations for operations/regulators
- [x] Write `reports/Business_Recommendations.md`

## Phase 7 — Final Presentation
- [x] Update `generate_presentation.py` with real data/findings (15 slides)
- [x] Add chart images/screenshots to deck (9 chart slides embedded)
- [x] Add recommendations slide(s)
- [x] Generate `presentation/Airline_Delay_Final.pptx`
- [x] Final review pass against original deliverables list

## Deliverables Tracker
- [x] Data Quality Report
- [x] EDA Report (10+ visualizations)
- [x] Interactive Dashboard (built, smoke-tested; awaiting user's visual walkthrough)
- [x] Business Recommendations
- [x] Final Presentation
