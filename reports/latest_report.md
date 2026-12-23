# Daily operations report: Tuesday, 22 December 2026

_Generated automatically by the pipeline at 2026-12-23 07:36 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 204 | 191 | ▲ 6.6% ✅ |
| GMV (₹) | 138,970 | 124,540 | ▲ 11.6% ✅ |
| Avg order value (₹) | 728 | 671 | ▲ 8.5% ✅ |
| Cancel rate | 6.4% | 3.0% | ▲ 109.0% ⚠️ |
| Late (> 40 min) | 29.8% | 32.7% | ▼ 8.7% ✅ |
| Avg rating | 4.28 | 4.22 | ▲ 1.5% ✅ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Pune | Dosa Corner | 144 | 11.8% | 3.63 |
| Bengaluru | Biryani Hub | 219 | 10.5% | 3.76 |
| Pune | Desi Junction | 156 | 9.6% | 3.91 |
| Bengaluru | Spice Dhaba | 213 | 9.4% | 3.93 |
| Hyderabad | Biryani Cafe | 170 | 9.4% | 3.71 |

## Data quality

121,561 raw rows checked, **652 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 137 |
| `missing_restaurant` | 154 |
| `non_positive_order_value` | 137 |
| `rating_out_of_range` | 77 |
| `distance_out_of_range` | 147 |
| `delivered_without_partner` | 0 |
