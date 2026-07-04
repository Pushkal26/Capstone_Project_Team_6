"""
Phase 5 - Interactive Dashboard
Airline Delay Intelligence Platform
Run with: streamlit run dashboard/app.py
"""
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ---------------- palette (dataviz skill reference instance) ----------------
CAT = {
    "blue": "#2a78d6", "aqua": "#1baf7a", "yellow": "#eda100", "green": "#008300",
    "violet": "#4a3aa7", "red": "#e34948", "magenta": "#e87ba4", "orange": "#eb6834",
}
SURFACE = "#fcfcfb"
INK_PRIMARY = "#0b0b0b"
INK_SECONDARY = "#52514e"
GRID = "#e1e0d9"

CAUSE_COLS = ["carrier_ct", "weather_ct", "nas_ct", "security_ct", "late_aircraft_ct"]
CAUSE_LABELS = {"carrier_ct": "Carrier", "weather_ct": "Weather", "nas_ct": "NAS",
                "security_ct": "Security", "late_aircraft_ct": "Late Aircraft"}
CAUSE_COLORS = {"Carrier": CAT["blue"], "Weather": CAT["aqua"], "NAS": CAT["yellow"],
                "Security": CAT["red"], "Late Aircraft": CAT["violet"]}
MONTH_NAMES = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

st.set_page_config(page_title="Airline Delay Intelligence Platform", layout="wide")

PLOTLY_LAYOUT = dict(
    paper_bgcolor=SURFACE, plot_bgcolor=SURFACE,
    font=dict(color=INK_SECONDARY, family="system-ui, -apple-system, Segoe UI, sans-serif"),
    title_font=dict(color=INK_PRIMARY, size=16),
    xaxis=dict(gridcolor=GRID, zeroline=False),
    yaxis=dict(gridcolor=GRID, zeroline=False),
    margin=dict(t=50, l=10, r=10, b=10),
)

@st.cache_data
def load_data():
    df = pd.read_parquet("data/cleaned_delay_data.parquet")
    return df

df = load_data()

st.title("Airline Delay Intelligence Platform")
st.caption("Analyze causes of flight delays and airport performance — U.S. DOT monthly operational statistics (2003-2026)")

# ---------------- Sidebar filters ----------------
st.sidebar.header("Filters")

year_min, year_max = int(df["year"].min()), int(df["year"].max())
year_range = st.sidebar.slider("Year range", year_min, year_max, (2018, year_max))

months = st.sidebar.multiselect("Month", options=list(range(1, 13)),
                                 format_func=lambda m: MONTH_NAMES[m-1], default=[])

airlines = sorted(df["carrier_name_canonical"].dropna().unique())
airline_sel = st.sidebar.multiselect("Airline", options=airlines, default=[])

airports = sorted(df["airport_name_canonical"].dropna().unique())
airport_sel = st.sidebar.multiselect("Airport", options=airports, default=[])

cause_options = list(CAUSE_LABELS.values())
cause_sel = st.sidebar.multiselect("Delay cause (affects cause breakdown chart only)",
                                    options=cause_options, default=cause_options)

# ---------------- Apply filters ----------------
mask = (df["year"] >= year_range[0]) & (df["year"] <= year_range[1])
if months:
    mask &= df["month"].isin(months)
if airline_sel:
    mask &= df["carrier_name_canonical"].isin(airline_sel)
if airport_sel:
    mask &= df["airport_name_canonical"].isin(airport_sel)

fdf = df.loc[mask]

if fdf.empty:
    st.warning("No data matches the selected filters.")
    st.stop()

# ---------------- KPIs ----------------
total_flights = fdf["arr_flights"].sum()
total_delayed = fdf["arr_del15"].sum()
total_cancelled = fdf["arr_cancelled"].sum()
delay_rate = total_delayed / total_flights * 100 if total_flights else 0
cancellation_rate = total_cancelled / total_flights * 100 if total_flights else 0
avg_delay_min = fdf.loc[fdf["arr_del15"] > 0, "avg_delay_per_flight"].mean()

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Flights", f"{total_flights:,.0f}")
k2.metric("Delay Rate (>=15 min)", f"{delay_rate:.1f}%")
k3.metric("Avg Delay Duration", f"{avg_delay_min:.0f} min")
k4.metric("Cancellation Rate", f"{cancellation_rate:.2f}%")

st.divider()

# ---------------- Row 1: Cause breakdown + monthly trend ----------------
c1, c2 = st.columns(2)

with c1:
    cause_cols_sel = [c for c in CAUSE_COLS if CAUSE_LABELS[c] in cause_sel] or CAUSE_COLS
    cause_totals = fdf[cause_cols_sel].sum()
    cause_share = (cause_totals / cause_totals.sum() * 100).round(1)
    labels = [CAUSE_LABELS[c] for c in cause_cols_sel]
    fig = go.Figure(go.Bar(
        x=cause_share.values, y=labels, orientation="h",
        marker_color=[CAUSE_COLORS[l] for l in labels],
        text=[f"{v}%" for v in cause_share.values], textposition="outside"))
    fig.update_layout(**PLOTLY_LAYOUT, title="Delay Cause Breakdown", xaxis_title="Share (%)")
    fig.update_yaxes(autorange="reversed")
    st.plotly_chart(fig, use_container_width=True)

with c2:
    monthly = fdf.groupby("month").apply(
        lambda g: g["arr_del15"].sum() / g["arr_flights"].sum() * 100, include_groups=False)
    fig = go.Figure(go.Scatter(
        x=[MONTH_NAMES[m-1] for m in monthly.index], y=monthly.values,
        mode="lines+markers", line=dict(color=CAT["blue"], width=2), marker=dict(size=7)))
    fig.update_layout(**PLOTLY_LAYOUT, title="Delay Rate by Month", yaxis_title="Delay rate (%)")
    st.plotly_chart(fig, use_container_width=True)

# ---------------- Row 2: Airline ranking + Airport ranking ----------------
c3, c4 = st.columns(2)
MIN_FLIGHTS_AIRLINE = 5_000
MIN_FLIGHTS_AIRPORT = 2_000

with c3:
    airline_agg = fdf.groupby("carrier_name_canonical", observed=True).agg(
        flights=("arr_flights", "sum"), delayed=("arr_del15", "sum"))
    airline_agg = airline_agg[airline_agg["flights"] >= MIN_FLIGHTS_AIRLINE]
    airline_agg["delay_rate"] = airline_agg["delayed"] / airline_agg["flights"] * 100
    top_airlines = airline_agg.sort_values("delay_rate", ascending=False).head(10)
    fig = go.Figure(go.Bar(
        x=top_airlines["delay_rate"].values[::-1], y=top_airlines.index[::-1],
        orientation="h", marker_color=CAT["red"]))
    fig.update_layout(**PLOTLY_LAYOUT, title="Top 10 Airlines by Delay Rate", xaxis_title="Delay rate (%)")
    st.plotly_chart(fig, use_container_width=True)

with c4:
    airport_agg = fdf.groupby("airport_name_canonical", observed=True).agg(
        flights=("arr_flights", "sum"), delayed=("arr_del15", "sum"))
    airport_agg = airport_agg[airport_agg["flights"] >= MIN_FLIGHTS_AIRPORT]
    airport_agg["delay_rate"] = airport_agg["delayed"] / airport_agg["flights"] * 100
    top_airports = airport_agg.sort_values("delay_rate", ascending=False).head(10)
    fig = go.Figure(go.Bar(
        x=top_airports["delay_rate"].values[::-1], y=top_airports.index[::-1],
        orientation="h", marker_color=CAT["orange"]))
    fig.update_layout(**PLOTLY_LAYOUT, title="Top 10 Airports by Delay Rate", xaxis_title="Delay rate (%)")
    st.plotly_chart(fig, use_container_width=True)

st.divider()

# ---------------- Row 3: Yearly trend ----------------
yearly = fdf.groupby("year").agg(
    flights=("arr_flights", "sum"), delayed=("arr_del15", "sum"), cancelled=("arr_cancelled", "sum"))
yearly["delay_rate"] = yearly["delayed"] / yearly["flights"] * 100
yearly["cancellation_rate"] = yearly["cancelled"] / yearly["flights"] * 100

fig = go.Figure(go.Scatter(
    x=yearly.index, y=yearly["delay_rate"], mode="lines+markers",
    line=dict(color=CAT["red"], width=2), marker=dict(size=6)))
fig.update_layout(**PLOTLY_LAYOUT, title="Delay Rate Trend by Year", yaxis_title="Delay rate (%)")
st.plotly_chart(fig, use_container_width=True)

with st.expander("View filtered data table"):
    st.dataframe(fdf[["year","month","carrier_name_canonical","airport_name_canonical",
                       "arr_flights","arr_del15","delay_rate","arr_cancelled",
                       "cancellation_rate","primary_delay_cause"]].head(1000))
