# Power BI report on top of the pipeline (about 2–3 hours)

The pipeline refreshes `data/marts/*.csv` every morning. This guide builds a Power BI report on those files, so the project covers **Python → SQL → Power BI** end to end.

## 1. Connect to the data (15 min)

Best option, because it stays live: load the CSVs straight from GitHub, so a refresh in Power BI picks up the bot's daily update.

1. **Get data → Web**, and paste:
   `https://raw.githubusercontent.com/Shravanidi/food-delivery-analytics-pipeline/main/data/marts/mart_daily_kpis.csv`
2. Repeat for `mart_city_month`, `mart_restaurant_scorecard`, `mart_hourly_demand`, `mart_sla_by_condition` and `mart_cancellations`.
3. In Power Query check the types: `order_date` and `month` as Date, the `_pct` columns as Decimal, `rain_day` as True/False.

(Offline option: Get data → Text/CSV from your local clone.)

## 2. Model (20 min)

1. **Modeling → New table**, and paste the `Date` table from the bottom of [`powerbi/measures.dax`](../powerbi/measures.dax).
2. **Table tools → Mark as date table** → column `Date`.
3. Relationships: `'Date'[Date]` 1 → * `mart_daily_kpis[order_date]`, and `'Date'[Date]` 1 → * `mart_city_month[month]`.
4. **Sort by column:** `Date[Month]` sorted by `Date[MonthNo]`.
5. Add all measures from `measures.dax` to a `_Measures` table.

Why the measures re-weight percentages: averaging daily late-rate percentages gives a quiet Monday the same weight as a festive Saturday. Weighting by orders gives the true rate.

## 3. Pages

### Page 1: Executive overview
| Visual | Fields |
|--------|--------|
| 6 cards | Orders, GMV (INR lakh), Avg Order Value, Late Rate, Cancel Rate, Avg Rating |
| Line + clustered column | X: Date[Date] · Columns: Orders · Line: Orders 7-day Avg |
| Clustered column | X: Date[Month] · Y: Orders · Legend: none · Tooltip: Orders MoM % |
| Slicer | Date[Date] (Between) |
| Card | Orders YoY % (with a ▲/▼ via conditional formatting) |

### Page 2: Cities and demand
| Visual | Fields |
|--------|--------|
| Line chart | mart_city_month: month × orders, Legend: city |
| Matrix | Rows: city · Columns: month · Values: late_pct (background-colour heat map) |
| Line chart | mart_hourly_demand: order_hour × avg_orders_per_day, Legend: day_type |

### Page 3: Delivery SLA
| Visual | Fields |
|--------|--------|
| Clustered column | X: distance_band · Y: SLA Late Rate · Legend: weather |
| Matrix | Rows: time_band, distance_band · Columns: weather · Values: SLA Late Rate, avg_rating |
| Bar | mart_cancellations: cancel_reason × Sum of cancelled_orders |
| Donut (the one place a donut is fine: 3 parts) | kitchen_speed × cancelled_orders |

### Page 4: Restaurant scorecard
| Visual | Fields |
|--------|--------|
| Card | Restaurants Needing Review |
| Table | restaurant_name, city, cuisine, orders, gmv_inr, cancel_rate_pct, avg_rating, health. Conditional icons on health |
| Scatter | X: avg_prep_min · Y: cancel_rate_pct · Size: orders · Legend: kitchen_speed · Details: restaurant_name |
| Slicers | city, cuisine, health |

## 4. Finish

- Theme: reuse `hr_theme.json` from the HR project for a consistent portfolio look.
- Titles state the finding: "Rain doubles late deliveries".
- Save as `powerbi/Food_Delivery_Report.pbix`, export a PDF, and screenshot each page into `images/powerbi_*.png`.
- Add the screenshots to the README under a "Power BI report" heading. Commit and push.
- Optional: publish to the Power BI Service and schedule a daily refresh at 8 AM IST, an hour after the pipeline runs.
