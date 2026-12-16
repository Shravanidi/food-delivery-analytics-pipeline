# Daily operations report: Tuesday, 15 December 2026

_Generated automatically by the pipeline at 2026-12-16 12:42 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 143 | 182 | ▼ 21.5% ⚠️ |
| GMV (₹) | 94,887 | 119,871 | ▼ 20.8% ⚠️ |
| Avg order value (₹) | 683 | 680 | ▲ 0.4% ✅ |
| Cancel rate | 2.8% | 3.4% | ▼ 16.6% ✅ |
| Late (> 40 min) | 32.4% | 34.0% | ▼ 4.8% ✅ |
| Avg rating | 4.22 | 4.19 | ▲ 0.7% ✅ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Pune | Dosa Corner | 142 | 12.0% | 3.55 |
| Bengaluru | Biryani Hub | 224 | 11.6% | 3.76 |
| Bengaluru | Green Corner | 264 | 9.5% | 3.76 |
| Mumbai | Spice Hub | 223 | 9.4% | 3.86 |
| Hyderabad | Biryani Cafe | 173 | 9.2% | 3.67 |

## Data quality

120,156 raw rows checked, **647 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 136 |
| `missing_restaurant` | 154 |
| `non_positive_order_value` | 135 |
| `rating_out_of_range` | 77 |
| `distance_out_of_range` | 145 |
| `delivered_without_partner` | 0 |
