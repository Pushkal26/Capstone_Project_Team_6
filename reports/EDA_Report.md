# Exploratory Data Analysis — Airline Delay Intelligence Platform

Data: `data/cleaned_delay_data.parquet` (427,666 airport x carrier x month records, 2003–2026).
Charts: `visuals/01_*.png` – `visuals/11_*.png`.

## 1. What Causes Delays? (`01_delay_cause_breakdown.png`)
Across all 427k records, delayed flights break down by cause:
- **Late Aircraft: 34.8%** (largest single cause — cascading/rotational delays)
- **NAS (National Air System, e.g. congestion/weather-adjacent ATC): 31.7%**
- **Carrier (airline-controlled, e.g. maintenance/crew): 29.6%**
- **Weather (extreme weather only): 3.6%**
- **Security: 0.2%** (negligible)

Takeaway: reported "Weather" delay is a small slice, but NAS delays are often
weather-adjacent (ATC ground stops, rerouting). Combined with Late Aircraft
being the top cause, this points to a **cascading-failure problem**: one
delayed rotation propagates through the day, more than a single dominant root
cause.

## 2. Seasonality (`02_monthly_delay_trend.png`)
Delay rate is not flat across the year — peaks in **summer (Jun–Aug)** driven
by thunderstorm season and holiday travel volume, with a secondary rise
around **December** holidays. Lowest delay rates occur in **Sep–Oct/Feb**
shoulder months.

## 3–4. Airline Performance (`03_top10_airlines_worst.png`, `04_top10_airlines_best.png`)
(Airlines with ≥50,000 total flights over the period, to avoid small-sample noise.)

**Highest delay rate:** Trans States Airlines (24.6%), JetBlue Airways (24.5%),
Frontier Airlines (24.1%), Allegiant Air, ExpressJet Airlines LLC.

**Most punctual:** Aloha Airlines (7.1%), Hawaiian Airlines (10.6%),
Horizon Air (14.7%).

Takeaway: low-cost/leisure carriers (JetBlue, Frontier, Allegiant, Spirit)
cluster at the high-delay end — consistent with tighter aircraft utilization
and fewer schedule buffers. Hawaiian/Aloha's island geography (fewer connecting
banks, less mainland weather/congestion exposure) likely explains their strong
punctuality.

## 5–6. Airport Performance (`05_top10_airports_delay.png`, `06_top10_airports_cancellation.png`)
(Airports with ≥20,000 total flights over the period.)

**Highest delay rate:** small regional/leisure airports (Aguadilla PR,
Orlando Sanford, Punta Gorda FL) plus **Newark Liberty (EWR)** — the only
major hub in the worst-delay list, reflecting chronic congestion in the
NY/NJ airspace.

**Highest cancellation rate:** Aspen/Pitkin County CO (5.6%), Springfield IL,
Kalamazoo/Battle Creek MI — small airports with weather-sensitive terrain
(mountain approaches) or thin schedules where a single cancellation swings the
rate heavily.

## 7–8. Volume & Delay Trend by Year (`07_yearly_flight_volume.png`, `08_yearly_delay_rate_trend.png`)
- Flight volume grew from ~3.8M (2003, partial reporting ramp-up) to a stable
  ~6–8M/year band from 2006 onward, with a sharp **2020 COVID dip** (5.0M
  flights) and full recovery by 2023–2025.
- Delay rate is cyclical (17–24% band) with no clear secular improvement
  trend; it dropped sharply in **2020 (9.3%)** — far fewer flights meant far
  less congestion — then rebounded to pre-pandemic levels (20–22%) by
  2022–2025 as volume recovered.
- **2020 cancellation rate spiked to 6.0%** (vs. ~1.3–2.2% in normal years),
  the clearest anomaly in the whole series, consistent with pandemic-driven
  schedule cuts.

## 9. Delay-Cause Correlation (`09_delay_cause_correlation.png`)
Carrier and Late Aircraft delays are highly correlated (**r = 0.85**) —
confirms the cascading-delay story: a carrier-caused delay early in the day
becomes a "late aircraft" delay for the next leg. NAS also correlates
strongly with Carrier (0.73) and Late Aircraft (0.76), suggesting congestion
events ripple across all three categories simultaneously. Security is the
most independent cause (correlations 0.35–0.51), as expected for a rare,
discrete event type.

## 10. Distribution of Delay Minutes (`10_arrival_delay_distribution.png`)
Total arrival delay minutes per airport-carrier-month is heavily
**right-skewed** — most records cluster at low totals, with a long tail of
high-volume hub/carrier combinations driving large absolute delay minutes.
This justifies using **rates** (delay_rate, cancellation_rate) rather than
raw counts/minutes when comparing airlines or airports of different sizes.

## 11. Delay Cause Composition Over Time (`11_delay_cause_share_over_time.png`)
The **Carrier** share of delays rose noticeably starting **2020–2022**
(from ~28% historically to 36–39%), while **NAS** share fell proportionally.
This suggests post-pandemic operational strain (staffing shortages, crew/
maintenance disruptions) shifted more of the delay burden onto airlines'
own operations, even as air traffic congestion (NAS) eased slightly relative
to historical norms.

## Summary of Key EDA Findings
1. Late Aircraft and NAS are the two largest delay causes; true "Weather" is
   small in isolation but likely underlies much of the NAS category.
2. Delays are strongly seasonal (peak in summer) and geographically
   concentrated (Newark stands out among major hubs).
3. Low-cost/leisure carriers show materially higher delay rates than legacy
   and island carriers.
4. 2020 is a clear structural outlier (low delay rate, high cancellation
   rate) due to pandemic volume collapse — should be treated separately in
   trend/statistical analysis.
5. Carrier-caused delay share has risen since 2020, a signal worth flagging
   to operations stakeholders.
