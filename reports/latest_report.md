# Daily operations report: Saturday, 26 December 2026

_Generated automatically by the pipeline at 2026-12-27 07:34 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 268 | 197 | ▲ 36.2% ✅ |
| GMV (₹) | 172,791 | 129,070 | ▲ 33.9% ✅ |
| Avg order value (₹) | 670 | 681 | ▼ 1.7% ⚠️ |
| Cancel rate | 3.7% | 3.8% | ▼ 1.7% ✅ |
| Late (> 40 min) | 31.4% | 31.5% | ▼ 0.2% ✅ |
| Avg rating | 4.22 | 4.26 | ▼ 0.8% ⚠️ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Pune | Dosa Corner | 136 | 12.5% | 3.63 |
| Bengaluru | Biryani Hub | 209 | 11.0% | 3.83 |
| Bengaluru | Spice Dhaba | 217 | 9.7% | 3.92 |
| Pune | Desi Junction | 145 | 9.7% | 3.89 |
| Hyderabad | Tandoor Corner | 136 | 9.6% | 3.9 |

## Data quality

122,384 raw rows checked, **656 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 138 |
| `missing_restaurant` | 155 |
| `non_positive_order_value` | 138 |
| `rating_out_of_range` | 78 |
| `distance_out_of_range` | 147 |
| `delivered_without_partner` | 0 |
