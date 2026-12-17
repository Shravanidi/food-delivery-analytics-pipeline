# Daily operations report: Wednesday, 16 December 2026

_Generated automatically by the pipeline at 2026-12-17 07:33 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 187 | 180 | ▲ 4.1% ✅ |
| GMV (₹) | 107,599 | 117,982 | ▼ 8.8% ⚠️ |
| Avg order value (₹) | 594 | 678 | ▼ 12.4% ⚠️ |
| Cancel rate | 3.2% | 3.3% | ▼ 3.0% ✅ |
| Late (> 40 min) | 34.8% | 33.3% | ▲ 4.4% ⚠️ |
| Avg rating | 4.21 | 4.20 | ▲ 0.3% ✅ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Pune | Dosa Corner | 142 | 12.7% | 3.55 |
| Bengaluru | Biryani Hub | 223 | 11.7% | 3.75 |
| Mumbai | Spice Hub | 220 | 9.5% | 3.86 |
| Bengaluru | Green Corner | 266 | 9.4% | 3.77 |
| Hyderabad | Biryani Cafe | 173 | 9.2% | 3.67 |

## Data quality

120,343 raw rows checked, **647 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 136 |
| `missing_restaurant` | 154 |
| `non_positive_order_value` | 135 |
| `rating_out_of_range` | 77 |
| `distance_out_of_range` | 145 |
| `delivered_without_partner` | 0 |
