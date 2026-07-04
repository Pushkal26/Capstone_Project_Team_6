# Data Quality Report — Airline_Delay_Cause.csv
- Rows: 428,330
- Columns: 21
- Year range: 2003–2026
- Unique carriers: 38
- Unique airports: 428

## Missing Values
| Column | Missing Count | Missing % |
|---|---|---|
| arr_flights | 664 | 0.155% |
| arr_del15 | 965 | 0.225% |
| carrier_ct | 664 | 0.155% |
| weather_ct | 664 | 0.155% |
| nas_ct | 664 | 0.155% |
| security_ct | 664 | 0.155% |
| late_aircraft_ct | 664 | 0.155% |
| arr_cancelled | 664 | 0.155% |
| arr_diverted | 664 | 0.155% |
| arr_delay | 664 | 0.155% |
| carrier_delay | 664 | 0.155% |
| weather_delay | 664 | 0.155% |
| nas_delay | 664 | 0.155% |
| security_delay | 664 | 0.155% |
| late_aircraft_delay | 664 | 0.155% |

## Duplicate Rows
- Fully duplicated rows: 0
- Duplicate (year, month, carrier, airport) keys: 0

## Negative Value Scan (should be 0 for all except arr_delay)
| Column | Negative Count |
|---|---|
| arr_flights | 0 |
| arr_del15 | 0 |
| carrier_ct | 0 |
| weather_ct | 0 |
| nas_ct | 1 |
| security_ct | 0 |
| late_aircraft_ct | 0 |
| arr_cancelled | 0 |
| arr_diverted | 0 |
| arr_delay | 0 |
| carrier_delay | 0 |
| weather_delay | 0 |
| nas_delay | 2 |
| security_delay | 0 |
| late_aircraft_delay | 0 |

## Consistency: sum(cause counts) vs arr_del15
- Rows compared: 427,365
- Rows with |diff| > 1: 22 (0.01%)
- Max abs diff: 4.00
- Mean abs diff: 0.0026

## Consistency: sum(cause delay minutes) vs arr_delay
- Rows compared: 427,666
- Rows with |diff| > 1: 65 (0.02%)
- Max abs diff: 1633.00
- Mean abs diff: 0.0407

## Consistency: arr_flights >= arr_del15 + arr_cancelled + arr_diverted
- Rows compared: 427,365
- Violations: 0 (0.00%)

## Fully-Missing Metric Rows
- Rows with ALL numeric metrics missing: 664

## Text Field Sanity
- `carrier`: 38 unique values, 0 with leading/trailing whitespace
- `carrier_name`: 51 unique values, 0 with leading/trailing whitespace
- `airport`: 428 unique values, 0 with leading/trailing whitespace
- `airport_name`: 462 unique values, 0 with leading/trailing whitespace

## Code Reuse Over Time
- 14 carrier codes map to more than one `carrier_name` (e.g. mergers/rebrands, code reassignment).
- 33 airport codes map to more than one `airport_name` (renames or reassignment).
- Not an error, but must be handled in cleaning: map each code to its most
  recent name as the canonical display label, while keeping the code as the
  stable join key.

## Summary & Recommendations
- Dataset is very clean overall: no duplicate keys, no logical violations on
  volume consistency, and negligible (<0.02%) inconsistency in cause-count and
  cause-delay-minute reconciliation.
- 664 rows (0.155%) are fully missing all numeric metrics — treat as
  "no data reported" for that carrier/airport/month; drop from
  rate-based analyses rather than imputing as zero.
- 3 rows have small negative values in `nas_ct`/`nas_delay` — likely rounding
  artifacts in source reporting; clip to 0 during cleaning.
- Carrier/airport code reuse (see above) should be resolved via a canonical
  name mapping before aggregating by name.
