"""
Food delivery operations dashboard.
Run locally:  streamlit run app/streamlit_app.py
Reads the mart tables the pipeline writes to data/marts/.
"""
import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
MARTS = ROOT / "data" / "marts"
NAVY, RED, GREY, LB = "#1F3A5F", "#C0392B", "#B8C4D0", "#7FA7D1"

st.set_page_config(page_title="Food Delivery Analytics", page_icon="🛵", layout="wide")


@st.cache_data
def load(name, dates=()):
    return pd.read_csv(MARTS / f"{name}.csv", parse_dates=list(dates))


daily = load("mart_daily_kpis", ["order_date"])
city = load("mart_city_month", ["month"])
score = load("mart_restaurant_scorecard")
hourly = load("mart_hourly_demand")
sla = load("mart_sla_by_condition")
cancels = load("mart_cancellations")

st.title("🛵 Food Delivery Analytics")
last_day = daily.order_date.max()
st.caption(f"4 cities · data up to {last_day:%d %b %Y} · refreshed daily by an automated pipeline (simulated order feed)")

# ---------- sidebar ----------
st.sidebar.header("Filters")
min_d, max_d = daily.order_date.min().date(), last_day.date()
start, end = st.sidebar.date_input("Date range", (max(min_d, (last_day - pd.Timedelta(days=89)).date()), max_d),
                                   min_value=min_d, max_value=max_d)
cities = st.sidebar.multiselect("Cities (Cities and Restaurants tabs)", sorted(city.city.unique()), default=sorted(city.city.unique()))
st.sidebar.markdown("---")
st.sidebar.markdown("**Built by Shravani Darvekar**  \nPython · DuckDB SQL · Streamlit · GitHub Actions")

d = daily[(daily.order_date.dt.date >= start) & (daily.order_date.dt.date <= end)]

tab1, tab2, tab3, tab4, tab5 = st.tabs(["Overview", "Cities", "Restaurants", "Delivery SLA", "Data quality"])

with tab1:
    c = st.columns(5)
    c[0].metric("Orders", f"{d.orders.sum():,}")
    c[1].metric("GMV", f"₹{d.gmv_inr.sum() / 1e5:,.1f} lakh")
    c[2].metric("Avg order value", f"₹{(d.gmv_inr.sum() / d.delivered_orders.sum()):,.0f}")
    c[3].metric("Late deliveries", f"{(d.late_pct * d.delivered_orders).sum() / d.delivered_orders.sum():.1f}%")
    c[4].metric("Cancel rate", f"{(d.cancel_rate_pct * d.orders).sum() / d.orders.sum():.1f}%")
    fig = px.bar(d, x="order_date", y="orders", color=d.rain_day.map({True: "Rain day", False: "Dry day"}),
                 color_discrete_map={"Rain day": RED, "Dry day": GREY}, labels={"order_date": "", "color": ""},
                 title="Orders per day")
    st.plotly_chart(fig, width="stretch")
    h = px.line(hourly, x="order_hour", y="avg_orders_per_day", color="day_type", markers=True,
                color_discrete_map={"Weekday": NAVY, "Weekend": RED},
                labels={"order_hour": "Hour of day", "avg_orders_per_day": "Avg orders", "day_type": ""},
                title="When do people order? Lunch and dinner peaks (all dates)")
    st.plotly_chart(h, width="stretch")

with tab2:
    cm = city[city.city.isin(cities)]
    st.plotly_chart(px.line(cm, x="month", y="orders", color="city", markers=True, title="Monthly orders by city"),
                    width="stretch")
    st.plotly_chart(px.line(cm, x="month", y="late_pct", color="city", title="Late-delivery rate by city (%)"),
                    width="stretch")

with tab3:
    s = score[score.city.isin(cities)]
    health = st.multiselect("Health", ["Star", "OK", "Needs review"], default=["Needs review"])
    st.caption("Last 90 days. 'Needs review' = cancel rate ≥ 7% or rating below 3.8.")
    st.dataframe(s[s.health.isin(health)].sort_values("cancel_rate_pct", ascending=False),
                 width="stretch", hide_index=True)
    st.plotly_chart(px.scatter(s, x="avg_prep_min", y="cancel_rate_pct", size="orders", color="kitchen_speed",
                               hover_name="restaurant_name", title="Slow kitchens cancel more",
                               labels={"avg_prep_min": "Avg prep time (min)", "cancel_rate_pct": "Cancel rate %"}),
                    width="stretch")

with tab4:
    g = sla.groupby(["weather", "distance_band"], as_index=False).apply(
        lambda x: pd.Series({"late_pct": (x.late_pct * x.delivered_orders).sum() / x.delivered_orders.sum()}))
    st.plotly_chart(px.bar(g, x="distance_band", y="late_pct", color="weather", barmode="group",
                           color_discrete_map={"Raining": RED, "Dry": NAVY},
                           title="Share of orders delivered after 40 minutes, by distance and weather",
                           labels={"late_pct": "Late %", "distance_band": "Distance"}), width="stretch")
    st.dataframe(sla, width="stretch", hide_index=True)
    cr = cancels.groupby("cancel_reason", as_index=False).cancelled_orders.sum().sort_values("cancelled_orders")
    st.plotly_chart(px.bar(cr, x="cancelled_orders", y="cancel_reason", orientation="h", title="Why orders are cancelled",
                           color_discrete_sequence=[NAVY]), width="stretch")

with tab5:
    log_path = ROOT / "reports" / "run_log.json"
    if log_path.exists():
        log = json.loads(log_path.read_text())
        st.write(f"Last pipeline run: **{log['run_at_utc']}** · {log['raw_rows']:,} raw rows · "
                 f"**{log['quarantined_rows']:,} quarantined**")
        st.bar_chart(pd.Series(log["rule_counts"], name="rows caught"))
    st.markdown("Every run checks each raw row against quality rules (duplicates, missing restaurant, "
                "non-positive value, rating outside 1–5, impossible distance) and quarantines failures "
                "instead of silently fixing them.")
