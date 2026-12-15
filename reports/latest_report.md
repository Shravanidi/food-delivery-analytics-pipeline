# Daily operations report: Monday, 14 December 2026

_Generated automatically by the pipeline at 2026-12-15 20:40 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 185 | 177 | ▲ 4.6% ✅ |
| GMV (₹) | 120,438 | 117,294 | ▲ 2.7% ✅ |
| Avg order value (₹) | 662 | 686 | ▼ 3.5% ⚠️ |
| Cancel rate | 1.6% | 3.3% | ▼ 51.2% ✅ |
| Late (> 40 min) | 38.5% | 34.2% | ▲ 12.5% ⚠️ |
| Avg rating | 4.02 | 4.19 | ▼ 4.0% ⚠️ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Pune | Dosa Corner | 142 | 12.0% | 3.55 |
| Bengaluru | Biryani Hub | 227 | 11.5% | 3.76 |
| Mumbai | Spice Hub | 223 | 9.9% | 3.86 |
| Bengaluru | Green Corner | 267 | 9.7% | 3.74 |
| Hyderabad | Biryani Cafe | 173 | 9.2% | 3.67 |

## Data quality

120,012 raw rows checked, **646 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 136 |
| `missing_restaurant` | 153 |
| `non_positive_order_value` | 135 |
| `rating_out_of_range` | 77 |
| `distance_out_of_range` | 145 |
| `delivered_without_partner` | 0 |
