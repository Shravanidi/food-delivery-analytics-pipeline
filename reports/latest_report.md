# Daily operations report: Wednesday, 09 December 2026

_Generated automatically by the pipeline at 2026-12-10 15:42 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 190 | 185 | ▲ 2.5% ✅ |
| GMV (₹) | 117,732 | 122,927 | ▼ 4.2% ⚠️ |
| Avg order value (₹) | 636 | 692 | ▼ 8.1% ⚠️ |
| Cancel rate | 2.6% | 3.7% | ▼ 28.4% ✅ |
| Late (> 40 min) | 40.0% | 33.4% | ▲ 19.8% ⚠️ |
| Avg rating | 4.20 | 4.16 | ▲ 0.9% ✅ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Bengaluru | Biryani Hub | 231 | 11.7% | 3.69 |
| Pune | Dosa Corner | 142 | 11.3% | 3.53 |
| Bengaluru | Green Corner | 266 | 10.2% | 3.74 |
| Hyderabad | Biryani Cafe | 170 | 10.0% | 3.65 |
| Mumbai | Spice Hub | 222 | 9.9% | 3.85 |

## Data quality

119,082 raw rows checked, **641 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 135 |
| `missing_restaurant` | 151 |
| `non_positive_order_value` | 135 |
| `rating_out_of_range` | 76 |
| `distance_out_of_range` | 144 |
| `delivered_without_partner` | 0 |
