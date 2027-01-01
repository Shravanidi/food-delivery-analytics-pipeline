# Daily operations report: Thursday, 31 December 2026

_Generated automatically by the pipeline at 2027-01-01 08:43 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 162 | 192 | ▼ 15.6% ⚠️ |
| GMV (₹) | 101,542 | 127,046 | ▼ 20.1% ⚠️ |
| Avg order value (₹) | 686 | 692 | ▼ 0.9% ⚠️ |
| Cancel rate | 8.6% | 3.9% | ▲ 121.2% ⚠️ |
| Late (> 40 min) | 29.1% | 30.5% | ▼ 4.7% ✅ |
| Avg rating | 4.24 | 4.22 | ▲ 0.5% ✅ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Pune | Dosa Corner | 139 | 10.8% | 3.77 |
| Bengaluru | Biryani Hub | 205 | 10.7% | 3.84 |
| Bengaluru | Spice Dhaba | 216 | 10.2% | 3.93 |
| Pune | Desi Junction | 148 | 9.5% | 3.89 |
| Mumbai | Biryani Dhaba | 214 | 8.9% | 3.87 |

## Data quality

123,274 raw rows checked, **661 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 139 |
| `missing_restaurant` | 158 |
| `non_positive_order_value` | 138 |
| `rating_out_of_range` | 78 |
| `distance_out_of_range` | 148 |
| `delivered_without_partner` | 0 |
