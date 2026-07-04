"""
Phase 4 - Statistical Analysis
Runs ANOVA, correlation, chi-square, and trend regression tests and writes
findings to reports/Statistical_Analysis.md
"""
import pandas as pd
import numpy as np
from scipy import stats

DATA_PATH = "data/cleaned_delay_data.parquet"
REPORT_PATH = "reports/Statistical_Analysis.md"
ALPHA = 0.05

df = pd.read_parquet(DATA_PATH)
df = df[df["arr_flights"] > 0].copy()

CAUSE_COLS = ["carrier_ct", "weather_ct", "nas_ct", "security_ct", "late_aircraft_ct"]
MIN_FLIGHTS_AIRLINE = 50_000
MIN_FLIGHTS_AIRPORT = 20_000

lines = ["# Statistical Analysis — Airline Delay Intelligence Platform\n",
         f"Significance level: alpha = {ALPHA}\n"]

# ---------------- 1. ANOVA: delay rate across carriers ----------------
lines.append("\n## 1. ANOVA — Does delay rate differ significantly across carriers?\n")
carrier_totals = df.groupby("carrier", observed=True)["arr_flights"].sum()
eligible_carriers = carrier_totals[carrier_totals >= MIN_FLIGHTS_AIRLINE].index
groups = [g["delay_rate"].dropna().values
          for c, g in df[df["carrier"].isin(eligible_carriers)].groupby("carrier", observed=True)]
groups = [g for g in groups if len(g) > 5]
f_stat, p_val = stats.f_oneway(*groups)
lines.append(f"- Carriers compared: {len(groups)} (>= {MIN_FLIGHTS_AIRLINE:,} total flights)\n")
lines.append(f"- F-statistic: {f_stat:.2f}, p-value: {p_val:.2e}\n")
verdict = "REJECT H0" if p_val < ALPHA else "FAIL TO REJECT H0"
lines.append(f"- H0: all carriers have equal mean delay rate. Result: **{verdict}** "
             f"— delay rate {'differs significantly' if p_val < ALPHA else 'does not differ significantly'} across carriers.\n")

# ---------------- 2. ANOVA: delay rate across airports ----------------
lines.append("\n## 2. ANOVA — Does delay rate differ significantly across airports?\n")
airport_totals = df.groupby("airport", observed=True)["arr_flights"].sum()
eligible_airports = airport_totals[airport_totals >= MIN_FLIGHTS_AIRPORT].index
groups_a = [g["delay_rate"].dropna().values
            for a, g in df[df["airport"].isin(eligible_airports)].groupby("airport", observed=True)]
groups_a = [g for g in groups_a if len(g) > 5]
f_stat_a, p_val_a = stats.f_oneway(*groups_a)
lines.append(f"- Airports compared: {len(groups_a)} (>= {MIN_FLIGHTS_AIRPORT:,} total flights)\n")
lines.append(f"- F-statistic: {f_stat_a:.2f}, p-value: {p_val_a:.2e}\n")
verdict_a = "REJECT H0" if p_val_a < ALPHA else "FAIL TO REJECT H0"
lines.append(f"- H0: all airports have equal mean delay rate. Result: **{verdict_a}** "
             f"— delay rate {'differs significantly' if p_val_a < ALPHA else 'does not differ significantly'} across airports.\n")

# ---------------- 3. Correlation: flight volume vs delay rate ----------------
lines.append("\n## 3. Correlation — Flight volume vs. delay rate (airport level, yearly)\n")
airport_year = df.groupby(["airport", "year"], observed=True).agg(
    flights=("arr_flights", "sum"), delayed=("arr_del15", "sum")).reset_index()
airport_year = airport_year[airport_year["flights"] > 0]
airport_year["delay_rate"] = airport_year["delayed"] / airport_year["flights"]
r, p_corr = stats.pearsonr(airport_year["flights"], airport_year["delay_rate"])
lines.append(f"- N = {len(airport_year):,} airport-year observations\n")
lines.append(f"- Pearson r = {r:.3f}, p-value: {p_corr:.2e}\n")
sig = "statistically significant" if p_corr < ALPHA else "not statistically significant"
direction = "positive" if r > 0 else "negative"
lines.append(f"- There is a {sig} {direction} correlation between annual flight volume and delay rate "
             f"at the airport level — busier airports tend to have {'higher' if r>0 else 'lower'} delay rates.\n")

# ---------------- 4. Chi-square: delay cause distribution across seasons ----------------
lines.append("\n## 4. Chi-square — Is delay cause distribution independent of season?\n")
season_cause = df.groupby("season", observed=True)[CAUSE_COLS].sum()
chi2, p_chi, dof, expected = stats.chi2_contingency(season_cause)
lines.append(f"- Contingency table: {season_cause.shape[0]} seasons x {season_cause.shape[1]} causes\n")
lines.append(f"- Chi-square = {chi2:.2f}, dof = {dof}, p-value: {p_chi:.2e}\n")
verdict_chi = "REJECT H0" if p_chi < ALPHA else "FAIL TO REJECT H0"
lines.append(f"- H0: delay cause distribution is independent of season. Result: **{verdict_chi}** "
             f"— the mix of delay causes {'changes' if p_chi < ALPHA else 'does not change'} significantly by season.\n")
lines.append("\nSeason x cause totals:\n\n")
lines.append(season_cause.to_markdown() + "\n")

# ---------------- 5. Trend regression: delay rate over years ----------------
lines.append("\n## 5. Trend Regression — Is delay rate improving or worsening over time?\n")
yearly = df[df["year"] < 2026].groupby("year").agg(
    flights=("arr_flights", "sum"), delayed=("arr_del15", "sum")).reset_index()
yearly["delay_rate"] = yearly["delayed"] / yearly["flights"] * 100

# Full period
res = stats.linregress(yearly["year"], yearly["delay_rate"])
slope, p_slope = res.slope, res.pvalue
lines.append(f"- Full period (2003-2025): slope = {slope:.3f} pct-points/year, "
              f"p-value: {p_slope:.3f}, R^2 = {res.rvalue**2:.3f}\n")
lines.append(f"  -> {'Significant' if p_slope < ALPHA else 'No significant'} linear trend over the full period "
              f"(2020 pandemic year is a major outlier distorting the fit).\n")

# Excluding 2020 outlier
yearly_ex2020 = yearly[yearly["year"] != 2020]
res2 = stats.linregress(yearly_ex2020["year"], yearly_ex2020["delay_rate"])
slope2, p_slope2 = res2.slope, res2.pvalue
lines.append(f"- Excluding 2020: slope = {slope2:.3f} pct-points/year, "
              f"p-value: {p_slope2:.3f}, R^2 = {res2.rvalue**2:.3f}\n")
lines.append(f"  -> {'Significant' if p_slope2 < ALPHA else 'No statistically significant'} linear trend "
              f"once the 2020 pandemic outlier is removed — delay rate is essentially "
              f"{'trending up' if slope2 > 0 else 'trending down'} but the year-to-year swings dominate.\n")

with open(REPORT_PATH, "w") as f:
    f.writelines(lines)

print(f"Report written to {REPORT_PATH}")
print("".join(lines))
