# Daily operations report: Tuesday, 08 December 2026

_Generated automatically by the pipeline at 2026-12-09 13:12 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 160 | 185 | ▼ 13.6% ⚠️ |
| GMV (₹) | 108,112 | 121,629 | ▼ 11.1% ⚠️ |
| Avg order value (₹) | 697 | 684 | ▲ 2.0% ✅ |
| Cancel rate | 3.1% | 3.6% | ▼ 12.7% ✅ |
| Late (> 40 min) | 37.4% | 32.0% | ▲ 16.9% ⚠️ |
| Avg rating | 4.16 | 4.16 | ▼ 0.0% ⚠️ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Bengaluru | Biryani Hub | 229 | 11.8% | 3.7 |
| Pune | Dosa Corner | 142 | 11.3% | 3.53 |
| Hyderabad | Biryani Cafe | 168 | 10.1% | 3.67 |
| Mumbai | Spice Hub | 222 | 9.9% | 3.82 |
| Bengaluru | Green Corner | 267 | 9.7% | 3.75 |

## Data quality

118,891 raw rows checked, **640 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 135 |
| `missing_restaurant` | 150 |
| `non_positive_order_value` | 135 |
| `rating_out_of_range` | 76 |
| `distance_out_of_range` | 144 |
| `delivered_without_partner` | 0 |
