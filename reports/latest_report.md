# Daily operations report: Saturday, 12 December 2026

_Generated automatically by the pipeline at 2026-12-13 14:46 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 168 | 193 | ▼ 12.8% ⚠️ |
| GMV (₹) | 104,516 | 128,362 | ▼ 18.6% ⚠️ |
| Avg order value (₹) | 666 | 690 | ▼ 3.4% ⚠️ |
| Cancel rate | 6.5% | 3.1% | ▲ 113.6% ⚠️ |
| Late (> 40 min) | 29.3% | 33.5% | ▼ 12.5% ✅ |
| Avg rating | 4.19 | 4.20 | ▼ 0.2% ⚠️ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Pune | Dosa Corner | 142 | 12.0% | 3.54 |
| Bengaluru | Biryani Hub | 228 | 11.4% | 3.74 |
| Mumbai | Spice Hub | 221 | 10.0% | 3.87 |
| Bengaluru | Green Corner | 268 | 9.7% | 3.74 |
| Hyderabad | Biryani Cafe | 169 | 9.5% | 3.63 |

## Data quality

119,624 raw rows checked, **644 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 135 |
| `missing_restaurant` | 153 |
| `non_positive_order_value` | 135 |
| `rating_out_of_range` | 77 |
| `distance_out_of_range` | 144 |
| `delivered_without_partner` | 0 |
