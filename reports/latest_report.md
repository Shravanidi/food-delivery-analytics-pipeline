# Daily operations report: Sunday, 29 November 2026

_Generated automatically by the pipeline at 2026-11-30 10:13 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 226 | 198 | ▲ 14.4% ✅ |
| GMV (₹) | 152,642 | 129,355 | ▲ 18.0% ✅ |
| Avg order value (₹) | 703 | 684 | ▲ 2.7% ✅ |
| Cancel rate | 4.0% | 4.2% | ▼ 5.5% ✅ |
| Late (> 40 min) | 26.7% | 32.2% | ▼ 17.2% ✅ |
| Avg rating | 4.21 | 4.24 | ▼ 0.7% ⚠️ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Bengaluru | Biryani Hub | 237 | 11.0% | 3.71 |
| Bengaluru | Green Corner | 264 | 10.6% | 3.77 |
| Hyderabad | Biryani Cafe | 165 | 10.3% | 3.62 |
| Pune | Dosa Corner | 147 | 9.5% | 3.55 |
| Mumbai | Spice Hub | 223 | 9.4% | 3.81 |

## Data quality

117,428 raw rows checked, **633 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 135 |
| `missing_restaurant` | 148 |
| `non_positive_order_value` | 134 |
| `rating_out_of_range` | 74 |
| `distance_out_of_range` | 142 |
| `delivered_without_partner` | 0 |
