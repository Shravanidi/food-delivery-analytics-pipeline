# Daily operations report: Monday, 21 December 2026

_Generated automatically by the pipeline at 2026-12-22 07:45 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 154 | 196 | ▼ 21.3% ⚠️ |
| GMV (₹) | 101,195 | 127,289 | ▼ 20.5% ⚠️ |
| Avg order value (₹) | 684 | 668 | ▲ 2.4% ✅ |
| Cancel rate | 3.9% | 2.7% | ▲ 43.2% ⚠️ |
| Late (> 40 min) | 29.7% | 33.9% | ▼ 12.4% ✅ |
| Avg rating | 4.23 | 4.19 | ▲ 1.0% ✅ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Pune | Dosa Corner | 139 | 11.5% | 3.57 |
| Bengaluru | Biryani Hub | 218 | 10.6% | 3.75 |
| Hyderabad | Biryani Cafe | 173 | 9.8% | 3.71 |
| Pune | Desi Junction | 160 | 9.4% | 3.89 |
| Hyderabad | Tandoor Corner | 141 | 9.2% | 3.83 |

## Data quality

121,356 raw rows checked, **651 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 137 |
| `missing_restaurant` | 154 |
| `non_positive_order_value` | 136 |
| `rating_out_of_range` | 77 |
| `distance_out_of_range` | 147 |
| `delivered_without_partner` | 0 |
