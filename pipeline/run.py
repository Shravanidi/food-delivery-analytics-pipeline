"""
Run the whole pipeline:  EXTRACT -> VALIDATE -> LOAD -> TRANSFORM (SQL marts) -> REPORT

    python -m pipeline.run                    # extract yesterday's orders, rebuild everything
    python -m pipeline.run --date 2026-11-29  # a specific day
    python -m pipeline.run --no-extract       # only rebuild from the raw files already present

The GitHub Action in .github/workflows/daily_pipeline.yml runs this every day.
"""
import argparse
import json
from datetime import date, datetime, timedelta, timezone

import duckdb
import pandas as pd

from pipeline import generate
from pipeline.config import MARTS, QUARANTINE, RAW, REFERENCE, REPORTS, SQL
from pipeline.quality import check
from pipeline.report import write_report

MART_FILES = ["mart_daily_kpis", "mart_city_month", "mart_restaurant_scorecard",
              "mart_hourly_demand", "mart_sla_by_condition", "mart_cancellations"]


def load_raw() -> pd.DataFrame:
    files = sorted(RAW.glob("*/*/orders_*.csv"))
    if not files:
        raise SystemExit("No raw files found. Run with --start/--end first.")
    df = pd.concat((pd.read_csv(f, dtype=str, keep_default_na=False) for f in files), ignore_index=True)
    return df.replace("", pd.NA)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", help="day to extract (default: yesterday, UTC)")
    ap.add_argument("--no-extract", action="store_true")
    a = ap.parse_args()

    # 1. EXTRACT
    if not a.no_extract:
        day = date.fromisoformat(a.date) if a.date else (datetime.now(timezone.utc).date() - timedelta(days=1))
        path, n = generate.write_day(day)
        print(f"[extract]   {n} rows -> {path.relative_to(RAW.parent.parent)}")

    # 2. VALIDATE
    raw = load_raw()
    clean, rejected, counts = check(raw)
    QUARANTINE.mkdir(parents=True, exist_ok=True)
    rejected.to_csv(QUARANTINE / "rejected_rows.csv", index=False)
    print(f"[validate]  {len(raw):,} raw rows, {len(rejected):,} quarantined: {counts}")

    # 3. LOAD into DuckDB (in-memory warehouse, rebuilt each run from raw files)
    con = duckdb.connect()
    con.register("clean_df", clean)
    con.execute("CREATE TABLE raw_orders AS SELECT * FROM clean_df")
    con.execute(f"CREATE TABLE restaurants AS SELECT * FROM read_csv_auto('{REFERENCE / 'restaurants.csv'}')")
    con.execute(f"CREATE TABLE delivery_partners AS SELECT * FROM read_csv_auto('{REFERENCE / 'delivery_partners.csv'}')")

    # 4. TRANSFORM: staging model, then marts (plain SQL files, run in order)
    for sql_file in ["stg_orders.sql"] + [f"{m}.sql" for m in MART_FILES]:
        con.execute((SQL / sql_file).read_text())
    MARTS.mkdir(parents=True, exist_ok=True)
    for m in MART_FILES:
        con.execute(f"SELECT * FROM {m}").df().to_csv(MARTS / f"{m}.csv", index=False)
    print(f"[transform] built stg_orders + {len(MART_FILES)} marts -> data/marts/")

    # 5. REPORT
    write_report(con, counts, len(raw), len(rejected))
    (REPORTS / "run_log.json").write_text(json.dumps({
        "run_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "raw_rows": len(raw), "quarantined_rows": len(rejected), "rule_counts": counts}, indent=2))
    print("[report]    reports/latest_report.md updated")


if __name__ == "__main__":
    main()
