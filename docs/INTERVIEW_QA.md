# Interview practice: Food delivery analytics pipeline

## 1. The 2-minute pitch

> "This project is an automated analytics pipeline for a food-delivery business in four cities. Every morning a GitHub Actions job extracts the previous day's orders, checks each row against six data-quality rules, and quarantines the bad ones. It loads the clean data into DuckDB, builds a staging model and six business marts in SQL, and writes a daily report comparing yesterday with the 7-day average. A Streamlit dashboard sits on top.
>
> The source is simulated, because there's no public live feed, but the pipeline would work unchanged on a real one. The main findings: distance and rain drive late deliveries. Beyond 6 km, 89% of orders are late, and rain doubles the late rate. Slow kitchens are a quarter of restaurants but cause half of all cancellations. So I'd recommend a smaller delivery radius in rain and prep-time alerts for slow kitchens."

## 2. About the project

**Q: Why is the data simulated? Isn't that cheating?**
No company publishes its live order feed. I built a realistic, reproducible simulator so I could practise the engineering parts: scheduling, validation, SQL modelling and reporting. I say clearly in the README that it's simulated. The extract step is the only part that would change for real data.

**Q: What is ETL? Is this ETL or ELT?**
Extract, Transform, Load. This is closer to ELT: I load clean raw rows into DuckDB first, then do the business transformations in SQL inside the database.

**Q: Why quarantine bad rows instead of fixing them?**
Silent fixes hide problems in the source. Quarantining keeps the analysis clean, records exactly what was wrong, and lets someone fix the source system.

**Q: What is a data mart?**
A small table built for one business purpose, like daily KPIs or the restaurant scorecard, so dashboards don't have to re-run heavy logic every time.

**Q: What is grain?**
What one row represents. `mart_daily_kpis` has a grain of one day; `stg_orders` has a grain of one order. Mixing grains causes double counting.

**Q: Why DuckDB?**
It's a fast analytical SQL database that runs inside Python with no server to set up, which is ideal for a pipeline running on a GitHub Actions machine.

**Q: How do you know the pipeline works?**
Unit tests for each quality rule and for the simulator's repeatability run before every pipeline run. If the tests fail, the job stops and nothing is committed.

**Q: How would you scale this for real?**
Replace the simulator with an API or database read, store data in a cloud warehouse (BigQuery, Snowflake), schedule with Airflow, manage SQL with dbt, and add alerting on failures.

## 3. Concepts to revise

- **Idempotent:** running the same day twice gives the same result (the seed is the date, and files are overwritten, not appended).
- **Cron:** `30 1 * * *` means minute 30, hour 1 (UTC), every day.
- **SLA:** service-level agreement; here, "delivered within 40 minutes".
- **GMV:** gross merchandise value, the total value of food sold.
- **Window functions:** `LAG` (previous row), `RANK` (position in a group), `SUM() OVER ()` (grand total next to each row).
- **Correlation vs causation:** rain and late deliveries move together, and here distance also matters. Check one factor while holding the others fixed (the SLA mart does this by splitting on all three).
