# Daily operations report: Friday, 11 December 2026

_Generated automatically by the pipeline at 2026-12-12 15:51 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 163 | 193 | ▼ 15.7% ⚠️ |
| GMV (₹) | 110,236 | 129,601 | ▼ 14.9% ⚠️ |
| Avg order value (₹) | 702 | 695 | ▲ 1.0% ✅ |
| Cancel rate | 3.7% | 3.2% | ▲ 14.4% ⚠️ |
| Late (> 40 min) | 33.1% | 33.9% | ▼ 2.3% ✅ |
| Avg rating | 4.25 | 4.19 | ▲ 1.5% ✅ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Bengaluru | Biryani Hub | 229 | 11.8% | 3.73 |
| Pune | Dosa Corner | 141 | 11.3% | 3.53 |
| Mumbai | Spice Hub | 224 | 9.8% | 3.86 |
| Bengaluru | Green Corner | 267 | 9.7% | 3.74 |
| Hyderabad | Biryani Cafe | 166 | 9.6% | 3.65 |

## Data quality

119,455 raw rows checked, **643 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 135 |
| `missing_restaurant` | 152 |
| `non_positive_order_value` | 135 |
| `rating_out_of_range` | 77 |
| `distance_out_of_range` | 144 |
| `delivered_without_partner` | 0 |
