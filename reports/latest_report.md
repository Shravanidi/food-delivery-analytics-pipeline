# Daily operations report: Monday, 28 December 2026

_Generated automatically by the pipeline at 2026-12-29 08:39 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 134 | 201 | ▼ 33.3% ⚠️ |
| GMV (₹) | 95,977 | 131,202 | ▼ 26.8% ⚠️ |
| Avg order value (₹) | 750 | 682 | ▲ 9.9% ✅ |
| Cancel rate | 4.5% | 4.3% | ▲ 4.5% ⚠️ |
| Late (> 40 min) | 35.2% | 30.0% | ▲ 17.5% ⚠️ |
| Avg rating | 4.24 | 4.26 | ▼ 0.4% ⚠️ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Pune | Dosa Corner | 138 | 11.6% | 3.68 |
| Bengaluru | Biryani Hub | 204 | 10.8% | 3.84 |
| Bengaluru | Spice Dhaba | 214 | 9.8% | 3.91 |
| Hyderabad | Tandoor Corner | 135 | 9.6% | 3.89 |
| Pune | Desi Junction | 146 | 9.6% | 3.9 |

## Data quality

122,750 raw rows checked, **658 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 138 |
| `missing_restaurant` | 156 |
| `non_positive_order_value` | 138 |
| `rating_out_of_range` | 78 |
| `distance_out_of_range` | 148 |
| `delivered_without_partner` | 0 |
