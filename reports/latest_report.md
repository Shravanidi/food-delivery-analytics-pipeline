# Daily operations report: Tuesday, 01 December 2026

_Generated automatically by the pipeline at 2026-12-02 23:02 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 163 | 196 | ▼ 17.0% ⚠️ |
| GMV (₹) | 104,726 | 129,238 | ▼ 19.0% ⚠️ |
| Avg order value (₹) | 671 | 685 | ▼ 2.1% ⚠️ |
| Cancel rate | 4.3% | 4.1% | ▲ 5.6% ⚠️ |
| Late (> 40 min) | 34.0% | 31.3% | ▲ 8.6% ⚠️ |
| Avg rating | 4.06 | 4.21 | ▼ 3.6% ⚠️ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Bengaluru | Biryani Hub | 238 | 10.9% | 3.7 |
| Bengaluru | Green Corner | 264 | 10.2% | 3.77 |
| Hyderabad | Biryani Cafe | 169 | 10.1% | 3.66 |
| Mumbai | Spice Hub | 225 | 9.8% | 3.8 |
| Pune | Dosa Corner | 144 | 9.7% | 3.53 |

## Data quality

117,752 raw rows checked, **635 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 135 |
| `missing_restaurant` | 150 |
| `non_positive_order_value` | 134 |
| `rating_out_of_range` | 74 |
| `distance_out_of_range` | 142 |
| `delivered_without_partner` | 0 |
