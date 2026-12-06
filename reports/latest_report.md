# Daily operations report: Saturday, 05 December 2026

_Generated automatically by the pipeline at 2026-12-06 09:10 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 225 | 189 | ▲ 19.2% ✅ |
| GMV (₹) | 149,489 | 126,068 | ▲ 18.6% ✅ |
| Avg order value (₹) | 689 | 696 | ▼ 1.0% ⚠️ |
| Cancel rate | 3.6% | 4.1% | ▼ 12.9% ✅ |
| Late (> 40 min) | 28.1% | 32.0% | ▼ 12.1% ✅ |
| Avg rating | 4.23 | 4.16 | ▲ 1.6% ✅ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Bengaluru | Biryani Hub | 235 | 11.5% | 3.7 |
| Mumbai | Spice Hub | 219 | 10.0% | 3.81 |
| Bengaluru | Green Corner | 266 | 9.8% | 3.75 |
| Hyderabad | Biryani Cafe | 165 | 9.7% | 3.66 |
| Bengaluru | Chaat Cafe | 234 | 9.4% | 3.84 |

## Data quality

118,327 raw rows checked, **638 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 135 |
| `missing_restaurant` | 150 |
| `non_positive_order_value` | 135 |
| `rating_out_of_range` | 75 |
| `distance_out_of_range` | 143 |
| `delivered_without_partner` | 0 |
