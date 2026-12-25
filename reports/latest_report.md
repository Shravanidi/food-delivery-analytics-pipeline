# Daily operations report: Thursday, 24 December 2026

_Generated automatically by the pipeline at 2026-12-25 07:53 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 150 | 202 | ▼ 25.6% ⚠️ |
| GMV (₹) | 96,216 | 133,519 | ▼ 27.9% ⚠️ |
| Avg order value (₹) | 659 | 686 | ▼ 3.9% ⚠️ |
| Cancel rate | 2.7% | 3.5% | ▼ 22.8% ✅ |
| Late (> 40 min) | 32.2% | 31.4% | ▲ 2.4% ⚠️ |
| Avg rating | 4.31 | 4.23 | ▲ 1.9% ✅ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Pune | Dosa Corner | 138 | 12.3% | 3.65 |
| Bengaluru | Biryani Hub | 221 | 10.9% | 3.81 |
| Bengaluru | Spice Dhaba | 211 | 9.5% | 3.92 |
| Hyderabad | Tandoor Corner | 139 | 9.4% | 3.88 |
| Pune | Desi Junction | 150 | 9.3% | 3.88 |

## Data quality

121,912 raw rows checked, **654 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 138 |
| `missing_restaurant` | 154 |
| `non_positive_order_value` | 137 |
| `rating_out_of_range` | 78 |
| `distance_out_of_range` | 147 |
| `delivered_without_partner` | 0 |
