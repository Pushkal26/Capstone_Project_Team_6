# Statistical Analysis — Airline Delay Intelligence Platform
Significance level: alpha = 0.05

## 1. ANOVA — Does delay rate differ significantly across carriers?
- Carriers compared: 35 (>= 50,000 total flights)
- F-statistic: 623.92, p-value: 0.00e+00
- H0: all carriers have equal mean delay rate. Result: **REJECT H0** — delay rate differs significantly across carriers.

## 2. ANOVA — Does delay rate differ significantly across airports?
- Airports compared: 257 (>= 20,000 total flights)
- F-statistic: 47.66, p-value: 0.00e+00
- H0: all airports have equal mean delay rate. Result: **REJECT H0** — delay rate differs significantly across airports.

## 3. Correlation — Flight volume vs. delay rate (airport level, yearly)
- N = 7,903 airport-year observations
- Pearson r = 0.052, p-value: 3.45e-06
- There is a statistically significant positive correlation between annual flight volume and delay rate at the airport level — busier airports tend to have higher delay rates.

## 4. Chi-square — Is delay cause distribution independent of season?
- Contingency table: 4 seasons x 5 causes
- Chi-square = 59143.88, dof = 12, p-value: 0.00e+00
- H0: delay cause distribution is independent of season. Result: **REJECT H0** — the mix of delay causes changes significantly by season.

Season x cause totals:

| season   |   carrier_ct |   weather_ct |      nas_ct |   security_ct |   late_aircraft_ct |
|:---------|-------------:|-------------:|------------:|--------------:|-------------------:|
| Fall     |  1.79743e+06 |       168187 | 2.0135e+06  |       13884   |        1.97609e+06 |
| Spring   |  2.14473e+06 |       237206 | 2.34904e+06 |       16998.5 |        2.57663e+06 |
| Summer   |  2.64049e+06 |       377037 | 2.64252e+06 |       22353   |        3.24644e+06 |
| Winter   |  2.26757e+06 |       301638 | 2.46036e+06 |       19546.8 |        2.60934e+06 |

## 5. Trend Regression — Is delay rate improving or worsening over time?
- Full period (2003-2025): slope = -0.090 pct-points/year, p-value: 0.331, R^2 = 0.045
  -> No significant linear trend over the full period (2020 pandemic year is a major outlier distorting the fit).
- Excluding 2020: slope = -0.031 pct-points/year, p-value: 0.640, R^2 = 0.011
  -> No statistically significant linear trend once the 2020 pandemic outlier is removed — delay rate is essentially trending down but the year-to-year swings dominate.
