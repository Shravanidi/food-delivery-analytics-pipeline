# Daily operations report: Monday, 07 December 2026

_Generated automatically by the pipeline at 2026-12-08 12:04 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 148 | 196 | ▼ 24.6% ⚠️ |
| GMV (₹) | 102,401 | 128,807 | ▼ 20.5% ⚠️ |
| Avg order value (₹) | 701 | 684 | ▲ 2.5% ✅ |
| Cancel rate | 1.4% | 4.0% | ▼ 65.9% ✅ |
| Late (> 40 min) | 39.7% | 30.1% | ▲ 31.7% ⚠️ |
| Avg rating | 3.99 | 4.19 | ▼ 4.8% ⚠️ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Bengaluru | Biryani Hub | 234 | 11.5% | 3.67 |
| Pune | Dosa Corner | 141 | 10.6% | 3.53 |
| Hyderabad | Biryani Cafe | 167 | 10.2% | 3.67 |
| Mumbai | Spice Hub | 220 | 10.0% | 3.82 |
| Bengaluru | Green Corner | 268 | 9.7% | 3.75 |

## Data quality

118,730 raw rows checked, **639 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 135 |
| `missing_restaurant` | 150 |
| `non_positive_order_value` | 135 |
| `rating_out_of_range` | 75 |
| `distance_out_of_range` | 144 |
| `delivered_without_partner` | 0 |
