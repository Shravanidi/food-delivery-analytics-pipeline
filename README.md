<div align="center">

# 🛵 Food Delivery Analytics Pipeline

**An automated, end-to-end analytics pipeline: it extracts orders every day, validates them, models them in SQL, and publishes a report and an interactive dashboard, with no manual steps.**

[![Daily data pipeline](https://github.com/Shravanidi/food-delivery-analytics-pipeline/actions/workflows/daily_pipeline.yml/badge.svg)](https://github.com/Shravanidi/food-delivery-analytics-pipeline/actions/workflows/daily_pipeline.yml)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![DuckDB](https://img.shields.io/badge/SQL-DuckDB-FFF000?logo=duckdb&logoColor=black)
![Streamlit](https://img.shields.io/badge/Dashboard-Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/Scheduled-GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)
![Tests](https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white)

[**📊 Live dashboard**](#live-dashboard) · [**📄 Today's report**](reports/latest_report.md) · [**🧱 Architecture**](#architecture) · [**🔎 Findings**](#key-findings) · [**📓 Notebook**](notebooks/pipeline_walkthrough.ipynb) · [**📈 Power BI**](#power-bi-report)

</div>

![Dashboard overview](images/app_overview.png)

## What it does

A food-delivery company operating in **Pune, Mumbai, Bengaluru and Hyderabad** wants a fresh operations report every morning, without an analyst running queries by hand. This project builds that pipeline:

| Step | What happens | Tool |
|------|--------------|------|
| **1. Extract** | Pull yesterday's orders into `data/raw/YYYY/MM/orders_YYYY-MM-DD.csv` | Python |
| **2. Validate** | Check every row against 6 quality rules; quarantine failures instead of silently fixing them | pandas |
| **3. Load** | Load clean rows and reference tables into an analytical database | DuckDB |
| **4. Transform** | Build a staging model and 6 business marts with plain SQL files | SQL (CTEs, window functions) |
| **5. Report** | Write a Markdown report with day-on-day KPIs, alerts and a trend chart | matplotlib |
| **6. Serve** | Interactive dashboard with filters and 5 tabs | Streamlit + Plotly |
| **7. Automate** | Everything above runs every day at 7:00 AM IST, and the bot commits the results | GitHub Actions |

**117,000+ orders** from Jan 2025 to today, growing every day.

## Architecture

```mermaid
flowchart LR
    A[Order source<br/>simulated daily feed] -->|extract| B[(data/raw<br/>daily CSV files)]
    B --> C{Quality checks<br/>6 rules}
    C -->|fail| Q[(quarantine)]
    C -->|pass| D[(DuckDB)]
    R[(reference<br/>restaurants, partners)] --> D
    D --> S[stg_orders.sql]
    S --> M1[mart_daily_kpis]
    S --> M2[mart_city_month]
    S --> M3[mart_restaurant_scorecard]
    S --> M4[mart_sla_by_condition]
    S --> M5[mart_hourly_demand]
    S --> M6[mart_cancellations]
    M1 & M2 & M3 & M4 & M5 & M6 --> APP[Streamlit dashboard]
    M1 & M3 --> REP[Daily report .md]
    GH[GitHub Actions<br/>cron 01:30 UTC] -.runs.-> A
```

## Key findings

| # | Finding | Number |
|---|---------|--------|
| 1 | **Distance is the biggest driver of late delivery** | Orders over 40 minutes: **16%** within 3 km, 45% at 3–6 km, **89%** beyond 6 km |
| 2 | **Rain doubles late deliveries** | Late rate **68%** in rain against 33% when dry; ratings fall from 4.20 to 3.76 |
| 3 | **Rain days are also busier** | Monsoon rain days average 18% more orders than dry monsoon days |
| 4 | **Slow kitchens drive cancellations** | 26% of restaurants have slow kitchens but cause **51%** of cancellations |
| 5 | **Dinner is the peak** | Peak at 8 PM; weekend peak is 34% higher than weekdays |
| 6 | **25 of 100 restaurants need review** | Cancel rate of 7% or more, or rating below 3.8, in the last 90 days |

**Recommendations:** cap the delivery radius at 6 km during rain and peak hours, add rain surge pay to bring more partners online, give slow kitchens prep-time alerts or longer promised times, and review the 25 flagged restaurants every week.

## Live dashboard

5 tabs: **Overview** (KPIs, daily orders, hourly demand) · **Cities** (monthly trend, late rate) · **Restaurants** (90-day scorecard with health flag) · **Delivery SLA** (rain × distance × peak) · **Data quality** (last run, rows quarantined per rule).

<table><tr>
<td><img src="images/app_Restaurants.png" alt="Restaurant scorecard"></td>
<td><img src="images/app_Delivery_SLA.png" alt="Delivery SLA"></td>
</tr></table>

> **Deploy it free:** [share.streamlit.io](https://share.streamlit.io) → *New app* → this repo → main file `app/streamlit_app.py`. Then put the app link here.

## Analysis notebook

[`notebooks/pipeline_walkthrough.ipynb`](notebooks/pipeline_walkthrough.ipynb) follows one day of raw data through the quality checks, loads the whole history into DuckDB with the same SQL the pipeline uses, and answers the business questions with charts: growth by city, what makes a delivery late (distance × rain × peak hour), how ratings drop after the 40-minute promise, and which kitchens cause cancellations. It renders directly on GitHub.

## Power BI report

The marts in `data/marts/` feed a 4-page Power BI report (Executive overview, Cities and demand, Delivery SLA, Restaurant scorecard). It loads the CSVs straight from this repo, so a refresh picks up the bot's daily run.

- Build steps: [`docs/POWER_BI_GUIDE.md`](docs/POWER_BI_GUIDE.md)
- DAX measures (re-weighted rates, time intelligence, Date table): [`powerbi/measures.dax`](powerbi/measures.dax)

## Data quality

Each run checks every raw row. Failures go to `data/quarantine/` with the rule they broke:

| Rule | Catches |
|------|---------|
| `duplicate_order_id` | The same order sent twice |
| `missing_restaurant` | Order with no restaurant |
| `non_positive_order_value` | Zero or negative bill |
| `rating_out_of_range` | Rating outside 1–5 |
| `distance_out_of_range` | Distance below 0 or above 30 km |
| `delivered_without_partner` | Delivered order with no delivery partner |

About **0.5%** of rows fail, and every count appears in the [daily report](reports/latest_report.md). The rules are covered by unit tests in `tests/`.

## SQL models

All business logic is in plain SQL files in [`sql/`](sql/), run in order by the pipeline:

| Model | Grain | Highlights |
|-------|-------|-----------|
| `stg_orders` | One row per valid order | Type casting, joins, derived fields (`is_late`, `net_food_value`) |
| `mart_daily_kpis` | Day | `COUNT(*) FILTER (WHERE …)`, cancel %, late %, GMV |
| `mart_city_month` | City × month | `LAG()` window for month-on-month growth |
| `mart_restaurant_scorecard` | Restaurant (last 90 days) | `RANK() OVER (PARTITION BY city …)`, `CASE` health flag |
| `mart_hourly_demand` | Hour × weekday/weekend | Average orders per day, for shift planning |
| `mart_sla_by_condition` | Weather × time band × distance | Late % and rating by condition |
| `mart_cancellations` | Kitchen speed × payment × reason | Share of all cancellations with `SUM() OVER ()` |

## Run it yourself

```bash
git clone https://github.com/Shravanidi/food-delivery-analytics-pipeline.git
cd food-delivery-analytics-pipeline
pip install -r requirements.txt

python -m pipeline.run --no-extract       # rebuild marts + report from existing data
python -m pipeline.run --date 2026-11-29  # extract and process one more day
pytest -q                                  # run the tests
streamlit run app/streamlit_app.py         # open the dashboard
```

## Project structure

```
food-delivery-analytics-pipeline/
├── .github/workflows/daily_pipeline.yml   # daily schedule
├── pipeline/
│   ├── generate.py      # EXTRACT (simulated source)
│   ├── quality.py       # VALIDATE (6 rules)
│   ├── run.py           # orchestrates LOAD → TRANSFORM → REPORT
│   ├── report.py        # REPORT (markdown + chart)
│   └── config.py
├── sql/                 # stg_orders + 6 marts
├── app/streamlit_app.py # dashboard
├── notebooks/           # walkthrough + analysis (Jupyter)
├── powerbi/             # DAX measures for the Power BI report
├── tests/               # pytest
├── data/
│   ├── raw/             # one CSV per day (grows daily)
│   ├── reference/       # restaurants, delivery partners
│   └── marts/           # analysis tables (refreshed daily)
├── reports/             # latest_report.md, latest_trend.png, run_log.json
└── docs/                # learning guide, interview Q&A, Power BI guide
```

## About the data

There is no public live feed of food-delivery orders, so `pipeline/generate.py` **simulates the source system**. Each day is generated from a seed based on its date, so any day can be reproduced exactly. Real-world patterns are built in (meal peaks, weekends, monsoon rain, slow kitchens, distance), and about 0.5% of rows are deliberately broken to exercise the quality checks. The pipeline, SQL, tests and dashboard would work unchanged on a real feed: replace `generate.write_day()` with an API or database call.

Commits titled `data: daily pipeline run …` are made by the GitHub Actions bot, not by hand.

## Author

**Shravani Darvekar** · B.Tech [Branch], [College] · [LinkedIn URL] · [Email]
