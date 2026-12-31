# Daily operations report: Wednesday, 30 December 2026

_Generated automatically by the pipeline at 2026-12-31 08:16 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 183 | 194 | ▼ 5.7% ⚠️ |
| GMV (₹) | 124,208 | 127,354 | ▼ 2.5% ⚠️ |
| Avg order value (₹) | 690 | 687 | ▲ 0.5% ✅ |
| Cancel rate | 1.6% | 4.0% | ▼ 59.3% ✅ |
| Late (> 40 min) | 29.4% | 30.5% | ▼ 3.5% ✅ |
| Avg rating | 4.10 | 4.24 | ▼ 3.3% ⚠️ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Pune | Dosa Corner | 139 | 10.8% | 3.77 |
| Bengaluru | Biryani Hub | 205 | 10.7% | 3.84 |
| Bengaluru | Spice Dhaba | 217 | 10.1% | 3.92 |
| Pune | Desi Junction | 147 | 9.5% | 3.89 |
| Hyderabad | Tandoor Corner | 134 | 9.0% | 3.92 |

## Data quality

123,111 raw rows checked, **660 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 139 |
| `missing_restaurant` | 157 |
| `non_positive_order_value` | 138 |
| `rating_out_of_range` | 78 |
| `distance_out_of_range` | 148 |
| `delivered_without_partner` | 0 |
