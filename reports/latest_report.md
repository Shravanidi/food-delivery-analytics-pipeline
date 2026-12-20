# Daily operations report: Saturday, 19 December 2026

_Generated automatically by the pipeline at 2026-12-20 06:50 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 225 | 182 | ▲ 23.9% ✅ |
| GMV (₹) | 153,268 | 115,755 | ▲ 32.4% ✅ |
| Avg order value (₹) | 687 | 662 | ▲ 3.8% ✅ |
| Cancel rate | 0.9% | 3.6% | ▼ 75.0% ✅ |
| Late (> 40 min) | 34.5% | 32.9% | ▲ 4.9% ⚠️ |
| Avg rating | 4.20 | 4.17 | ▲ 0.8% ✅ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Pune | Dosa Corner | 141 | 11.3% | 3.61 |
| Bengaluru | Biryani Hub | 222 | 10.8% | 3.76 |
| Hyderabad | Biryani Cafe | 172 | 9.9% | 3.65 |
| Bengaluru | Green Corner | 259 | 8.9% | 3.77 |
| Mumbai | Spice Hub | 226 | 8.8% | 3.88 |

## Data quality

120,957 raw rows checked, **649 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 136 |
| `missing_restaurant` | 154 |
| `non_positive_order_value` | 136 |
| `rating_out_of_range` | 77 |
| `distance_out_of_range` | 146 |
| `delivered_without_partner` | 0 |
