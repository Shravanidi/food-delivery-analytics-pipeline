# Daily operations report: Sunday, 06 December 2026

_Generated automatically by the pipeline at 2026-12-07 10:12 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 254 | 198 | ▲ 28.6% ✅ |
| GMV (₹) | 159,285 | 131,338 | ▲ 21.3% ✅ |
| Avg order value (₹) | 658 | 689 | ▼ 4.5% ⚠️ |
| Cancel rate | 4.7% | 3.7% | ▲ 26.8% ⚠️ |
| Late (> 40 min) | 26.9% | 30.6% | ▼ 12.0% ✅ |
| Avg rating | 4.21 | 4.19 | ▲ 0.5% ✅ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Bengaluru | Biryani Hub | 237 | 11.8% | 3.69 |
| Pune | Dosa Corner | 141 | 10.6% | 3.54 |
| Hyderabad | Biryani Cafe | 166 | 10.2% | 3.67 |
| Mumbai | Spice Hub | 218 | 10.1% | 3.82 |
| Bengaluru | Green Corner | 268 | 9.7% | 3.75 |

## Data quality

118,581 raw rows checked, **638 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 135 |
| `missing_restaurant` | 150 |
| `non_positive_order_value` | 135 |
| `rating_out_of_range` | 75 |
| `distance_out_of_range` | 143 |
| `delivered_without_partner` | 0 |
