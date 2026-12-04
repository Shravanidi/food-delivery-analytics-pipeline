# Daily operations report: Thursday, 03 December 2026

_Generated automatically by the pipeline at 2026-12-04 02:18 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 178 | 197 | ▼ 9.5% ⚠️ |
| GMV (₹) | 117,568 | 128,697 | ▼ 8.6% ⚠️ |
| Avg order value (₹) | 688 | 680 | ▲ 1.1% ✅ |
| Cancel rate | 3.9% | 4.1% | ▼ 3.1% ✅ |
| Late (> 40 min) | 31.6% | 31.2% | ▲ 1.1% ⚠️ |
| Avg rating | 4.32 | 4.16 | ▲ 3.8% ✅ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Bengaluru | Biryani Hub | 234 | 11.1% | 3.7 |
| Bengaluru | Green Corner | 263 | 10.3% | 3.77 |
| Mumbai | Spice Hub | 223 | 9.9% | 3.79 |
| Pune | Dosa Corner | 144 | 9.7% | 3.53 |
| Mumbai | Biryani Dhaba | 200 | 9.5% | 3.93 |

## Data quality

117,931 raw rows checked, **636 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 135 |
| `missing_restaurant` | 150 |
| `non_positive_order_value` | 134 |
| `rating_out_of_range` | 74 |
| `distance_out_of_range` | 143 |
| `delivered_without_partner` | 0 |
