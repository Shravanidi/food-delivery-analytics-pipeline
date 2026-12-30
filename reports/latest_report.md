# Daily operations report: Tuesday, 29 December 2026

_Generated automatically by the pipeline at 2026-12-30 08:15 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 176 | 198 | ▼ 11.2% ⚠️ |
| GMV (₹) | 117,255 | 130,457 | ▼ 10.1% ⚠️ |
| Avg order value (₹) | 694 | 692 | ▲ 0.4% ✅ |
| Cancel rate | 4.0% | 4.4% | ▼ 9.0% ✅ |
| Late (> 40 min) | 27.8% | 30.7% | ▼ 9.6% ✅ |
| Avg rating | 4.15 | 4.26 | ▼ 2.5% ⚠️ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Pune | Dosa Corner | 138 | 11.6% | 3.73 |
| Bengaluru | Biryani Hub | 202 | 10.9% | 3.85 |
| Bengaluru | Spice Dhaba | 216 | 10.2% | 3.91 |
| Pune | Desi Junction | 147 | 9.5% | 3.89 |
| Hyderabad | Tandoor Corner | 135 | 8.9% | 3.89 |

## Data quality

122,927 raw rows checked, **659 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 139 |
| `missing_restaurant` | 156 |
| `non_positive_order_value` | 138 |
| `rating_out_of_range` | 78 |
| `distance_out_of_range` | 148 |
| `delivered_without_partner` | 0 |
