"""
Phase 3 - Exploratory Data Analysis
Generates 11 visualizations into visuals/ and a narrative EDA report.
Palette follows the dataviz skill's validated reference palette.
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

DATA_PATH = "data/cleaned_delay_data.parquet"
VIS_DIR = "visuals"

# --- palette (reference instance from dataviz skill) ---
CAT = {
    "blue": "#2a78d6", "aqua": "#1baf7a", "yellow": "#eda100", "green": "#008300",
    "violet": "#4a3aa7", "red": "#e34948", "magenta": "#e87ba4", "orange": "#eb6834",
}
SURFACE = "#fcfcfb"
INK_PRIMARY = "#0b0b0b"
INK_SECONDARY = "#52514e"
INK_MUTED = "#898781"
GRID = "#e1e0d9"
BASELINE = "#c3c2b7"

plt.rcParams.update({
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE,
    "axes.edgecolor": BASELINE, "axes.labelcolor": INK_SECONDARY,
    "text.color": INK_PRIMARY, "xtick.color": INK_MUTED, "ytick.color": INK_MUTED,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
    "font.family": "sans-serif", "axes.spines.top": False, "axes.spines.right": False,
    "figure.dpi": 130,
})

df = pd.read_parquet(DATA_PATH)

CAUSE_COLS = ["carrier_ct", "weather_ct", "nas_ct", "security_ct", "late_aircraft_ct"]
CAUSE_LABELS = {"carrier_ct": "Carrier", "weather_ct": "Weather", "nas_ct": "NAS",
                "security_ct": "Security", "late_aircraft_ct": "Late Aircraft"}
CAUSE_COLORS = [CAT["blue"], CAT["aqua"], CAT["yellow"], CAT["red"], CAT["violet"]]

MIN_FLIGHTS_AIRLINE = 50_000
MIN_FLIGHTS_AIRPORT = 20_000

def save(fig, name):
    fig.tight_layout()
    fig.savefig(f"{VIS_DIR}/{name}.png", facecolor=SURFACE, bbox_inches="tight")
    plt.close(fig)
    print(f"saved {name}.png")

# ---------- 1. Delay cause breakdown (overall) ----------
cause_totals = df[CAUSE_COLS].sum()
cause_share = (cause_totals / cause_totals.sum() * 100).round(1)
fig, ax = plt.subplots(figsize=(7, 5))
labels = [CAUSE_LABELS[c] for c in CAUSE_COLS]
ax.barh(labels, cause_share.values, color=CAUSE_COLORS)
for i, v in enumerate(cause_share.values):
    ax.text(v + 0.8, i, f"{v}%", va="center", color=INK_PRIMARY, fontsize=10)
ax.set_xlabel("Share of delayed flights (%)")
ax.set_title("What Causes Flight Delays? (2003-2026)", loc="left", fontweight="bold")
ax.invert_yaxis()
save(fig, "01_delay_cause_breakdown")

# ---------- 2. Monthly/seasonal delay trend ----------
monthly = df.groupby("month").apply(lambda g: g["arr_del15"].sum() / g["arr_flights"].sum())
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(monthly.index, monthly.values * 100, color=CAT["blue"], linewidth=2, marker="o", markersize=5)
ax.set_xticks(range(1, 13))
ax.set_xticklabels(["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"])
ax.set_ylabel("Delay rate (%)")
ax.set_title("Delay Rate by Month (Seasonality)", loc="left", fontweight="bold")
save(fig, "02_monthly_delay_trend")

# ---------- 3. Top 10 airlines by delay rate (worst) ----------
airline_agg = df.groupby("carrier_name_canonical", observed=True).agg(
    flights=("arr_flights", "sum"), delayed=("arr_del15", "sum"))
airline_agg = airline_agg[airline_agg["flights"] >= MIN_FLIGHTS_AIRLINE]
airline_agg["delay_rate"] = airline_agg["delayed"] / airline_agg["flights"] * 100
worst = airline_agg.sort_values("delay_rate", ascending=False).head(10)
fig, ax = plt.subplots(figsize=(8, 6))
ax.barh(worst.index[::-1], worst["delay_rate"].values[::-1], color=CAT["red"])
ax.set_xlabel("Delay rate (%)")
ax.set_title("Top 10 Airlines — Highest Delay Rate", loc="left", fontweight="bold")
save(fig, "03_top10_airlines_worst")

# ---------- 4. Top 10 airlines most punctual ----------
best = airline_agg.sort_values("delay_rate", ascending=True).head(10)
fig, ax = plt.subplots(figsize=(8, 6))
ax.barh(best.index[::-1], best["delay_rate"].values[::-1], color=CAT["green"])
ax.set_xlabel("Delay rate (%)")
ax.set_title("Top 10 Airlines — Most Punctual", loc="left", fontweight="bold")
save(fig, "04_top10_airlines_best")

# ---------- 5. Top 10 airports by delay rate ----------
airport_agg = df.groupby("airport_name_canonical", observed=True).agg(
    flights=("arr_flights", "sum"), delayed=("arr_del15", "sum"), cancelled=("arr_cancelled", "sum"))
airport_agg = airport_agg[airport_agg["flights"] >= MIN_FLIGHTS_AIRPORT]
airport_agg["delay_rate"] = airport_agg["delayed"] / airport_agg["flights"] * 100
airport_agg["cancellation_rate"] = airport_agg["cancelled"] / airport_agg["flights"] * 100
worst_airports = airport_agg.sort_values("delay_rate", ascending=False).head(10)
fig, ax = plt.subplots(figsize=(8, 6))
ax.barh(worst_airports.index[::-1], worst_airports["delay_rate"].values[::-1], color=CAT["orange"])
ax.set_xlabel("Delay rate (%)")
ax.set_title("Top 10 Airports — Highest Delay Rate", loc="left", fontweight="bold")
save(fig, "05_top10_airports_delay")

# ---------- 6. Top 10 airports by cancellation rate ----------
worst_cancel = airport_agg.sort_values("cancellation_rate", ascending=False).head(10)
fig, ax = plt.subplots(figsize=(8, 6))
ax.barh(worst_cancel.index[::-1], worst_cancel["cancellation_rate"].values[::-1], color=CAT["magenta"])
ax.set_xlabel("Cancellation rate (%)")
ax.set_title("Top 10 Airports — Highest Cancellation Rate", loc="left", fontweight="bold")
save(fig, "06_top10_airports_cancellation")

# ---------- 7. Yearly total flights (volume) ----------
yearly = df[df["year"] < 2026].groupby("year").agg(
    flights=("arr_flights", "sum"), delayed=("arr_del15", "sum"), cancelled=("arr_cancelled", "sum"))
yearly["delay_rate"] = yearly["delayed"] / yearly["flights"] * 100
yearly["cancellation_rate"] = yearly["cancelled"] / yearly["flights"] * 100
fig, ax = plt.subplots(figsize=(9, 5))
ax.bar(yearly.index, yearly["flights"] / 1e6, color=CAT["blue"])
ax.set_ylabel("Total arrival flights (millions)")
ax.set_title("Reported Flight Volume by Year", loc="left", fontweight="bold")
save(fig, "07_yearly_flight_volume")

# ---------- 8. Yearly delay rate trend ----------
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(yearly.index, yearly["delay_rate"], color=CAT["red"], linewidth=2, marker="o", markersize=4)
ax.set_ylabel("Delay rate (%)")
ax.set_title("Delay Rate Trend by Year", loc="left", fontweight="bold")
save(fig, "08_yearly_delay_rate_trend")

# ---------- 9. Correlation heatmap of delay causes ----------
corr = df[CAUSE_COLS].corr()
corr.index = corr.columns = [CAUSE_LABELS[c] for c in CAUSE_COLS]
fig, ax = plt.subplots(figsize=(6, 5))
im = ax.imshow(corr.values, cmap="RdBu_r", vmin=-1, vmax=1)
ax.set_xticks(range(len(corr))); ax.set_xticklabels(corr.columns, rotation=45, ha="right")
ax.set_yticks(range(len(corr))); ax.set_yticklabels(corr.columns)
for i in range(len(corr)):
    for j in range(len(corr)):
        ax.text(j, i, f"{corr.values[i,j]:.2f}", ha="center", va="center",
                color="white" if abs(corr.values[i,j]) > 0.6 else INK_PRIMARY, fontsize=9)
ax.grid(False)
fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
ax.set_title("Correlation Between Delay-Cause Counts", loc="left", fontweight="bold")
save(fig, "09_delay_cause_correlation")

# ---------- 10. Distribution of arrival delay minutes ----------
sample = df.loc[df["arr_delay"] > 0, "arr_delay"]
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(sample.clip(upper=sample.quantile(0.99)), bins=40, color=CAT["blue"], edgecolor=SURFACE)
ax.set_xlabel("Total arrival delay minutes (per airport-carrier-month, clipped at p99)")
ax.set_ylabel("Number of records")
ax.set_title("Distribution of Reported Arrival Delay Minutes", loc="left", fontweight="bold")
save(fig, "10_arrival_delay_distribution")

# ---------- 11. Delay cause share over time (stacked, 100%) ----------
cause_by_year = df[df["year"] < 2026].groupby("year")[CAUSE_COLS].sum()
cause_share_year = cause_by_year.div(cause_by_year.sum(axis=1), axis=0) * 100
fig, ax = plt.subplots(figsize=(10, 5))
bottom = np.zeros(len(cause_share_year))
for col, color in zip(CAUSE_COLS, CAUSE_COLORS):
    ax.bar(cause_share_year.index, cause_share_year[col], bottom=bottom,
           color=color, label=CAUSE_LABELS[col], width=0.7,
           edgecolor=SURFACE, linewidth=1)
    bottom += cause_share_year[col].values
ax.set_ylabel("Share of delay causes (%)")
ax.set_title("Delay Cause Composition by Year", loc="left", fontweight="bold")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=5, frameon=False)
save(fig, "11_delay_cause_share_over_time")

print("\nAll 11 visualizations saved to visuals/")

# Save aggregates for use in report writing / dashboard
airline_agg.to_csv("data/airline_aggregates.csv")
airport_agg.to_csv("data/airport_aggregates.csv")
yearly.to_csv("data/yearly_aggregates.csv")
monthly.to_csv("data/monthly_delay_rate.csv", header=["delay_rate"])
cause_share.to_csv("data/cause_share_overall.csv", header=["pct"])
