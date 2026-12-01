# Daily operations report: Monday, 30 November 2026

_Generated automatically by the pipeline at 2026-12-01 17:47 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 159 | 201 | ▼ 20.8% ⚠️ |
| GMV (₹) | 99,032 | 132,434 | ▼ 25.2% ⚠️ |
| Avg order value (₹) | 639 | 688 | ▼ 7.2% ⚠️ |
| Cancel rate | 2.5% | 4.1% | ▼ 38.3% ✅ |
| Late (> 40 min) | 27.7% | 32.1% | ▼ 13.7% ✅ |
| Avg rating | 4.15 | 4.22 | ▼ 1.7% ⚠️ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Bengaluru | Biryani Hub | 235 | 11.1% | 3.7 |
| Bengaluru | Green Corner | 262 | 10.3% | 3.77 |
| Hyderabad | Biryani Cafe | 168 | 10.1% | 3.64 |
| Mumbai | Spice Hub | 223 | 9.9% | 3.8 |
| Mumbai | Biryani Dhaba | 197 | 9.6% | 3.92 |

## Data quality

117,588 raw rows checked, **634 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 135 |
| `missing_restaurant` | 149 |
| `non_positive_order_value` | 134 |
| `rating_out_of_range` | 74 |
| `distance_out_of_range` | 142 |
| `delivered_without_partner` | 0 |
