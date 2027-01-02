# Daily operations report: Friday, 01 January 2027

_Generated automatically by the pipeline at 2027-01-02 08:04 UTC._

## KPIs vs the previous 7-day average

| Metric | Yesterday | 7-day avg | Change |
|---|---:|---:|---|
| Orders | 122 | 194 | ▼ 37.0% ⚠️ |
| GMV (₹) | 79,872 | 127,806 | ▼ 37.5% ⚠️ |
| Avg order value (₹) | 671 | 696 | ▼ 3.6% ⚠️ |
| Cancel rate | 2.5% | 4.8% | ▼ 48.3% ✅ |
| Late (> 40 min) | 31.9% | 30.1% | ▲ 6.0% ⚠️ |
| Avg rating | 4.19 | 4.21 | ▼ 0.4% ⚠️ |

![Trend](latest_trend.png)

## Restaurants that need review (last 90 days)

| City | Restaurant | Orders | Cancel rate | Avg rating |
|---|---|---:|---:|---:|
| Bengaluru | Biryani Hub | 202 | 11.4% | 3.84 |
| Pune | Dosa Corner | 139 | 10.8% | 3.76 |
| Bengaluru | Spice Dhaba | 213 | 10.3% | 3.95 |
| Pune | Desi Junction | 146 | 9.6% | 3.9 |
| Mumbai | Spice Hub | 222 | 9.0% | 3.91 |

## Data quality

123,397 raw rows checked, **662 quarantined** (0.54%).

| Rule | Rows caught |
|---|---:|
| `duplicate_order_id` | 139 |
| `missing_restaurant` | 158 |
| `non_positive_order_value` | 139 |
| `rating_out_of_range` | 78 |
| `distance_out_of_range` | 148 |
| `delivered_without_partner` | 0 |
