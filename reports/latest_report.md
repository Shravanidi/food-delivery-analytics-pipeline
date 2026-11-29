# Daily operations report: Saturday, 28 November 2026

_Generated automatically by the pipeline at 2026-11-29 20:31 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 263 | 193 | ▲ 36.0% ✅ |
| GMV (₹) | 177,002 | 124,017 | ▲ 42.7% ✅ |
| Avg order value (₹) | 694 | 674 | ▲ 3.0% ✅ |
| Cancel rate | 3.0% | 4.3% | ▼ 29.8% ✅ |
| Late (> 40 min) | 29.8% | 32.1% | ▼ 7.2% ✅ |
| Avg rating | 4.18 | 4.24 | ▼ 1.5% ⚠️ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Bengaluru | Green Corner | 264 | 11.0% | 3.79 |
| Bengaluru | Biryani Hub | 234 | 10.3% | 3.71 |
| Hyderabad | Biryani Cafe | 167 | 10.2% | 3.61 |
| Pune | Dosa Corner | 146 | 9.6% | 3.55 |
| Mumbai | Biryani Dhaba | 199 | 9.5% | 3.88 |

## Data quality

117,201 raw rows checked, **632 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 135 |
| `missing_restaurant` | 148 |
| `non_positive_order_value` | 133 |
| `rating_out_of_range` | 74 |
| `distance_out_of_range` | 142 |
| `delivered_without_partner` | 0 |
