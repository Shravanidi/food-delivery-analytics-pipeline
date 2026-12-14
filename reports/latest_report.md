# Daily operations report: Sunday, 13 December 2026

_Generated automatically by the pipeline at 2026-12-14 16:01 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 201 | 184 | ▲ 9.0% ✅ |
| GMV (₹) | 126,781 | 121,938 | ▲ 4.0% ✅ |
| Avg order value (₹) | 654 | 686 | ▼ 4.7% ⚠️ |
| Cancel rate | 3.5% | 3.5% | ▼ 0.4% ✅ |
| Late (> 40 min) | 30.9% | 33.6% | ▼ 8.2% ✅ |
| Avg rating | 4.17 | 4.19 | ▼ 0.5% ⚠️ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Pune | Dosa Corner | 140 | 12.1% | 3.54 |
| Bengaluru | Biryani Hub | 227 | 11.5% | 3.76 |
| Mumbai | Spice Hub | 223 | 10.3% | 3.87 |
| Bengaluru | Green Corner | 268 | 9.7% | 3.74 |
| Hyderabad | Biryani Cafe | 170 | 9.4% | 3.65 |

## Data quality

119,826 raw rows checked, **645 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 135 |
| `missing_restaurant` | 153 |
| `non_positive_order_value` | 135 |
| `rating_out_of_range` | 77 |
| `distance_out_of_range` | 145 |
| `delivered_without_partner` | 0 |
