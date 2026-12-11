# Daily operations report: Thursday, 10 December 2026

_Generated automatically by the pipeline at 2026-12-11 16:51 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 208 | 189 | ▲ 10.0% ✅ |
| GMV (₹) | 151,282 | 124,785 | ▲ 21.2% ✅ |
| Avg order value (₹) | 745 | 687 | ▲ 8.5% ✅ |
| Cancel rate | 2.4% | 3.4% | ▼ 30.1% ✅ |
| Late (> 40 min) | 29.1% | 34.2% | ▼ 15.0% ✅ |
| Avg rating | 4.34 | 4.18 | ▲ 3.8% ✅ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Bengaluru | Biryani Hub | 231 | 11.7% | 3.69 |
| Pune | Dosa Corner | 142 | 11.3% | 3.53 |
| Hyderabad | Biryani Cafe | 169 | 10.1% | 3.65 |
| Bengaluru | Green Corner | 265 | 9.8% | 3.74 |
| Mumbai | Spice Hub | 224 | 9.8% | 3.85 |

## Data quality

119,291 raw rows checked, **642 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 135 |
| `missing_restaurant` | 151 |
| `non_positive_order_value` | 135 |
| `rating_out_of_range` | 77 |
| `distance_out_of_range` | 144 |
| `delivered_without_partner` | 0 |
