# Daily operations report: Friday, 04 December 2026

_Generated automatically by the pipeline at 2026-12-05 09:29 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 169 | 193 | ▼ 12.4% ⚠️ |
| GMV (₹) | 118,905 | 126,392 | ▼ 5.9% ⚠️ |
| Avg order value (₹) | 739 | 681 | ▲ 8.6% ✅ |
| Cancel rate | 4.7% | 3.9% | ▲ 20.7% ⚠️ |
| Late (> 40 min) | 36.0% | 30.8% | ▲ 17.0% ⚠️ |
| Avg rating | 4.17 | 4.19 | ▼ 0.5% ⚠️ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Bengaluru | Biryani Hub | 234 | 11.5% | 3.69 |
| Mumbai | Spice Hub | 221 | 10.0% | 3.8 |
| Bengaluru | Green Corner | 265 | 9.8% | 3.77 |
| Bengaluru | Chaat Cafe | 232 | 9.5% | 3.83 |
| Pune | Desi Junction | 160 | 9.4% | 3.89 |

## Data quality

118,101 raw rows checked, **637 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 135 |
| `missing_restaurant` | 150 |
| `non_positive_order_value` | 135 |
| `rating_out_of_range` | 74 |
| `distance_out_of_range` | 143 |
| `delivered_without_partner` | 0 |
