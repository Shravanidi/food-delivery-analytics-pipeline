"""REPORT step: write reports/latest_report.md and a trend chart for the latest day."""
from datetime import datetime, timezone

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from pipeline.config import DELIVERY_SLA_MIN, REPORTS

NAVY, RED, GREY = "#1F3A5F", "#C0392B", "#B8C4D0"


def arrow(now, base, higher_is_good=True):
    if base in (None, 0) or now is None:
        return ""
    change = (now - base) / base * 100
    good = (change >= 0) == higher_is_good
    return f"{'▲' if change >= 0 else '▼'} {abs(change):.1f}% {'✅' if good else '⚠️'}"


def write_report(con, rule_counts, raw_rows, rejected_rows):
    REPORTS.mkdir(parents=True, exist_ok=True)
    k = con.execute("SELECT * FROM mart_daily_kpis ORDER BY order_date").df()
    last = k.iloc[-1]
    prev7 = k.iloc[-8:-1]
    day = last.order_date.date() if hasattr(last.order_date, "date") else last.order_date

    rows = [
        ("Orders", f"{last.orders:,.0f}", f"{prev7.orders.mean():,.0f}", arrow(last.orders, prev7.orders.mean())),
        ("GMV (₹)", f"{last.gmv_inr:,.0f}", f"{prev7.gmv_inr.mean():,.0f}", arrow(last.gmv_inr, prev7.gmv_inr.mean())),
        ("Avg order value (₹)", f"{last.avg_order_value_inr:,.0f}", f"{prev7.avg_order_value_inr.mean():,.0f}",
         arrow(last.avg_order_value_inr, prev7.avg_order_value_inr.mean())),
        ("Cancel rate", f"{last.cancel_rate_pct:.1f}%", f"{prev7.cancel_rate_pct.mean():.1f}%",
         arrow(last.cancel_rate_pct, prev7.cancel_rate_pct.mean(), higher_is_good=False)),
        (f"Late (> {DELIVERY_SLA_MIN} min)", f"{last.late_pct:.1f}%", f"{prev7.late_pct.mean():.1f}%",
         arrow(last.late_pct, prev7.late_pct.mean(), higher_is_good=False)),
        ("Avg rating", f"{last.avg_rating:.2f}", f"{prev7.avg_rating.mean():.2f}", arrow(last.avg_rating, prev7.avg_rating.mean())),
    ]
    review = con.execute("""
        SELECT city, restaurant_name, orders, cancel_rate_pct, avg_rating
        FROM mart_restaurant_scorecard WHERE health = 'Needs review'
        ORDER BY cancel_rate_pct DESC LIMIT 5""").df()

    # chart: last 90 days of orders and late %
    t = k.tail(90)
    fig, ax = plt.subplots(figsize=(10, 3.6), dpi=120)
    ax.bar(t.order_date, t.orders, color=[RED if r else GREY for r in t.rain_day], width=0.8)
    ax.set_ylabel("Orders per day"); ax.spines[["top", "right"]].set_visible(False)
    ax2 = ax.twinx(); ax2.plot(t.order_date, t.late_pct.rolling(7, min_periods=1).mean(), color=NAVY, lw=2)
    ax2.set_ylabel("Late % (7-day avg)", color=NAVY); ax2.spines[["top"]].set_visible(False)
    ax.set_title("Last 90 days: orders per day (red = rain day) and late-delivery rate", loc="left",
                 fontweight="bold", color=NAVY, fontsize=11)
    fig.tight_layout(); fig.savefig(REPORTS / "latest_trend.png"); plt.close(fig)

    lines = [
        f"# Daily operations report: {day:%A, %d %B %Y}", "",
        f"_Generated automatically by the pipeline at {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC._", "",
        "## KPIs vs the previous 7-day average", "",
        "| Metric | Yesterday | 7-day avg | Change |", "|---|---:|---:|---|",
        *[f"| {a} | {b} | {c} | {d} |" for a, b, c, d in rows], "",
        "![Trend](latest_trend.png)", "",
        "## Restaurants that need review (last 90 days)", "",
        "| City | Restaurant | Orders | Cancel rate | Avg rating |", "|---|---|---:|---:|---:|",
        *[f"| {r.city} | {r.restaurant_name} | {r.orders} | {r.cancel_rate_pct}% | {r.avg_rating} |" for r in review.itertuples()],
        "", "## Data quality", "",
        f"{raw_rows:,} raw rows checked, **{rejected_rows:,} quarantined** ({rejected_rows / raw_rows:.2%}).", "",
        "| Rule | Rows caught |", "|---|---:|",
        *[f"| `{k_}` | {v} |" for k_, v in rule_counts.items()], "",
    ]
    (REPORTS / "latest_report.md").write_text("\n".join(lines))
