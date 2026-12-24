# Daily operations report: Wednesday, 23 December 2026

_Generated automatically by the pipeline at 2026-12-24 07:40 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 199 | 200 | ▼ 0.5% ⚠️ |
| GMV (₹) | 126,370 | 130,837 | ▼ 3.4% ⚠️ |
| Avg order value (₹) | 651 | 677 | ▼ 3.9% ⚠️ |
| Cancel rate | 2.5% | 3.6% | ▼ 29.5% ✅ |
| Late (> 40 min) | 28.9% | 32.3% | ▼ 10.5% ✅ |
| Avg rating | 4.24 | 4.23 | ▲ 0.3% ✅ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Pune | Dosa Corner | 141 | 12.1% | 3.62 |
| Bengaluru | Biryani Hub | 220 | 10.5% | 3.78 |
| Pune | Desi Junction | 155 | 9.7% | 3.88 |
| Bengaluru | Spice Dhaba | 210 | 9.5% | 3.94 |
| Hyderabad | Tandoor Corner | 140 | 9.3% | 3.85 |

## Data quality

121,761 raw rows checked, **653 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 138 |
| `missing_restaurant` | 154 |
| `non_positive_order_value` | 137 |
| `rating_out_of_range` | 77 |
| `distance_out_of_range` | 147 |
| `delivered_without_partner` | 0 |
