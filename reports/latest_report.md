# Daily operations report: Sunday, 20 December 2026

_Generated automatically by the pipeline at 2026-12-21 07:37 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 243 | 190 | ▲ 28.1% ✅ |
| GMV (₹) | 158,766 | 122,720 | ▲ 29.4% ✅ |
| Avg order value (₹) | 676 | 665 | ▲ 1.7% ✅ |
| Cancel rate | 3.3% | 2.8% | ▲ 19.6% ⚠️ |
| Late (> 40 min) | 32.8% | 33.6% | ▼ 2.5% ✅ |
| Avg rating | 4.31 | 4.17 | ▲ 3.4% ✅ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Pune | Dosa Corner | 141 | 11.3% | 3.61 |
| Bengaluru | Biryani Hub | 220 | 10.5% | 3.75 |
| Hyderabad | Biryani Cafe | 174 | 9.8% | 3.71 |
| Hyderabad | Tandoor Corner | 139 | 9.4% | 3.84 |
| Pune | Desi Junction | 160 | 9.4% | 3.9 |

## Data quality

121,201 raw rows checked, **650 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 136 |
| `missing_restaurant` | 154 |
| `non_positive_order_value` | 136 |
| `rating_out_of_range` | 77 |
| `distance_out_of_range` | 147 |
| `delivered_without_partner` | 0 |
