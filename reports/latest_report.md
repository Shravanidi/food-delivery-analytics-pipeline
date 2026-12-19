# Daily operations report: Friday, 18 December 2026

_Generated automatically by the pipeline at 2026-12-19 06:43 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 195 | 177 | ▲ 10.2% ✅ |
| GMV (₹) | 132,093 | 112,633 | ▲ 17.3% ✅ |
| Avg order value (₹) | 699 | 662 | ▲ 5.6% ✅ |
| Cancel rate | 3.1% | 3.6% | ▼ 15.5% ✅ |
| Late (> 40 min) | 30.7% | 33.2% | ▼ 7.6% ✅ |
| Avg rating | 4.23 | 4.17 | ▲ 1.5% ✅ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Pune | Dosa Corner | 142 | 12.0% | 3.6 |
| Bengaluru | Biryani Hub | 224 | 10.7% | 3.75 |
| Bengaluru | Green Corner | 266 | 9.4% | 3.76 |
| Mumbai | Spice Hub | 223 | 9.4% | 3.87 |
| Hyderabad | Biryani Cafe | 173 | 9.2% | 3.68 |

## Data quality

120,731 raw rows checked, **648 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 136 |
| `missing_restaurant` | 154 |
| `non_positive_order_value` | 136 |
| `rating_out_of_range` | 77 |
| `distance_out_of_range` | 145 |
| `delivered_without_partner` | 0 |
