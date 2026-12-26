# Daily operations report: Friday, 25 December 2026

_Generated automatically by the pipeline at 2026-12-26 07:35 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 202 | 196 | ▲ 3.2% ✅ |
| GMV (₹) | 128,703 | 129,554 | ▼ 0.7% ⚠️ |
| Avg order value (₹) | 685 | 683 | ▲ 0.2% ✅ |
| Cancel rate | 6.9% | 3.2% | ▲ 113.6% ⚠️ |
| Late (> 40 min) | 32.4% | 31.2% | ▲ 3.8% ⚠️ |
| Avg rating | 4.22 | 4.26 | ▼ 0.9% ⚠️ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Pune | Dosa Corner | 138 | 12.3% | 3.65 |
| Bengaluru | Biryani Hub | 214 | 11.2% | 3.81 |
| Hyderabad | Tandoor Corner | 136 | 10.3% | 3.91 |
| Bengaluru | Spice Dhaba | 215 | 9.8% | 3.93 |
| Pune | Desi Junction | 144 | 9.0% | 3.89 |

## Data quality

122,115 raw rows checked, **655 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 138 |
| `missing_restaurant` | 154 |
| `non_positive_order_value` | 138 |
| `rating_out_of_range` | 78 |
| `distance_out_of_range` | 147 |
| `delivered_without_partner` | 0 |
