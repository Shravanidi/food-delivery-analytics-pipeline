# Daily operations report: Sunday, 27 December 2026

_Generated automatically by the pipeline at 2026-12-28 08:33 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 230 | 203 | ▲ 13.4% ✅ |
| GMV (₹) | 154,169 | 131,859 | ▲ 16.9% ✅ |
| Avg order value (₹) | 698 | 679 | ▲ 2.8% ✅ |
| Cancel rate | 3.9% | 4.2% | ▼ 6.9% ✅ |
| Late (> 40 min) | 25.3% | 31.0% | ▼ 18.5% ✅ |
| Avg rating | 4.29 | 4.26 | ▲ 0.7% ✅ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Pune | Dosa Corner | 139 | 12.2% | 3.65 |
| Bengaluru | Biryani Hub | 206 | 10.7% | 3.82 |
| Bengaluru | Spice Dhaba | 215 | 9.8% | 3.91 |
| Hyderabad | Tandoor Corner | 136 | 9.6% | 3.89 |
| Pune | Desi Junction | 146 | 9.6% | 3.91 |

## Data quality

122,615 raw rows checked, **657 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 138 |
| `missing_restaurant` | 155 |
| `non_positive_order_value` | 138 |
| `rating_out_of_range` | 78 |
| `distance_out_of_range` | 148 |
| `delivered_without_partner` | 0 |
