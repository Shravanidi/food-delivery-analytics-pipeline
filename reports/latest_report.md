# Daily operations report: Thursday, 17 December 2026

_Generated automatically by the pipeline at 2026-12-18 06:56 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 192 | 179 | ▲ 7.1% ✅ |
| GMV (₹) | 123,971 | 116,534 | ▲ 6.4% ✅ |
| Avg order value (₹) | 674 | 672 | ▲ 0.3% ✅ |
| Cancel rate | 4.2% | 3.4% | ▲ 23.0% ⚠️ |
| Late (> 40 min) | 33.7% | 32.6% | ▲ 3.4% ⚠️ |
| Avg rating | 4.12 | 4.20 | ▼ 1.9% ⚠️ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Pune | Dosa Corner | 143 | 11.9% | 3.58 |
| Bengaluru | Biryani Hub | 225 | 10.7% | 3.75 |
| Bengaluru | Green Corner | 263 | 9.5% | 3.77 |
| Mumbai | Spice Hub | 222 | 9.5% | 3.86 |
| Hyderabad | Biryani Cafe | 173 | 9.2% | 3.67 |

## Data quality

120,536 raw rows checked, **648 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 136 |
| `missing_restaurant` | 154 |
| `non_positive_order_value` | 136 |
| `rating_out_of_range` | 77 |
| `distance_out_of_range` | 145 |
| `delivered_without_partner` | 0 |
