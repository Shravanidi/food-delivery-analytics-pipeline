# Learning guide: understand this pipeline in 2 days

You don't need to write Python from scratch for interviews, but you must be able to **explain every box in the architecture diagram** and **read every SQL file**.

## Day 1: Run it and follow the data (3 hours)

1. Install Python 3.11, then `pip install -r requirements.txt`.
2. Run `python -m pipeline.run --date 2026-11-30`. Read the 4 lines it prints: extract, validate, transform, report.
3. Open the new file in `data/raw/2026/11/`. Find one broken row. Which quality rule catches it?
4. Open `data/quarantine/rejected_rows.csv`. Look at the `failed_rule` column.
5. Open `reports/latest_report.md`. Which numbers changed?
6. Run `streamlit run app/streamlit_app.py` and click through all 5 tabs.
7. Run `pytest -q`. Then break a rule on purpose (change `between(1, 5)` to `between(1, 4)` in `quality.py`), run the tests again, watch one fail, and undo the change.

## Day 2: Read the SQL (3 hours)

Open the `sql/` files in order. For each, write in your notebook: what is the grain (one row = ?), and what question does it answer?

You can query everything with DuckDB in Python:

```python
import duckdb
duckdb.sql("SELECT * FROM 'data/marts/mart_daily_kpis.csv' ORDER BY order_date DESC LIMIT 7")
```

New SQL ideas in this project:

| Idea | Where | Meaning |
|------|-------|---------|
| `COUNT(*) FILTER (WHERE status = 'delivered')` | mart_daily_kpis | Count only some rows inside one aggregate |
| `GROUP BY ALL` | several marts | DuckDB shortcut: group by every non-aggregated column |
| `WINDOW w AS (...)` | mart_city_month | Name a window once and reuse it |
| `INTERVAL 90 DAY` | mart_restaurant_scorecard | Date arithmetic |
| `TRY_CAST` | stg_orders | Convert type; give NULL instead of an error |

## The automation

`.github/workflows/daily_pipeline.yml` tells GitHub: every day at 01:30 UTC, start a fresh Linux machine, install Python, run the tests, run the pipeline, and commit the new files. See runs under the repo's **Actions** tab. You can also click **Run workflow** to start it by hand.

Note: GitHub pauses scheduled workflows in repos with no activity for 60 days. Re-enable it from the Actions tab if that happens.

## Deploy the dashboard (15 min)

1. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
2. Click **Create app**, choose this repo, branch `main`, and file `app/streamlit_app.py`.
3. Copy the app URL into the README's *Live dashboard* section and your resume.
