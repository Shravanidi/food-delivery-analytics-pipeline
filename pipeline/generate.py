"""
EXTRACT step: produce one day's raw order file.

There is no public API for live food-delivery orders, so this module SIMULATES
the source system. Each day's data is generated from a seed based on the date,
so re-running a day gives exactly the same file. Realistic patterns are built
in: lunch and dinner peaks, busier weekends, monsoon rain slowing deliveries,
slow kitchens causing cancellations, late orders getting worse ratings. About
0.5% of rows are deliberately broken (duplicates, missing values, impossible
numbers) so the quality step has real work to do.

Usage:
    python -m pipeline.generate --date 2026-11-29
    python -m pipeline.generate --start 2025-01-01 --end 2026-11-28
"""
import argparse
import csv
import math
import random
from datetime import date, datetime, timedelta

from pipeline.config import CITIES, RAW, REFERENCE

CUISINES = [("North Indian", 22), ("Biryani", 18), ("South Indian", 14), ("Chinese", 12),
            ("Pizza", 10), ("Burgers", 8), ("Desserts", 6), ("Healthy", 5), ("Street Food", 5)]
NAMES = ["Spice", "Tandoor", "Dosa", "Biryani", "Curry", "Wok", "Slice", "Bun", "Sweet", "Green",
         "Chaat", "Masala", "Royal", "Urban", "Desi", "Punjabi", "Udupi", "Hyderabadi", "Mumbai", "Coastal"]
SUFFIX = ["House", "Kitchen", "Corner", "Express", "Point", "Junction", "Bowl", "Dhaba", "Cafe", "Hub"]
ZONES = {"Pune": ["Kothrud", "Baner", "Hinjewadi", "Viman Nagar", "Hadapsar"],
         "Mumbai": ["Andheri", "Bandra", "Powai", "Thane", "Dadar"],
         "Bengaluru": ["Koramangala", "Indiranagar", "Whitefield", "HSR Layout", "Jayanagar"],
         "Hyderabad": ["Gachibowli", "Madhapur", "Banjara Hills", "Kukatpally", "Secunderabad"]}
CITY_WEIGHT = {"Pune": 2, "Mumbai": 3, "Bengaluru": 3, "Hyderabad": 2}
PAYMENTS = [("UPI", 58), ("Card", 18), ("Cash on Delivery", 14), ("Wallet", 10)]
FIELDS = ["order_id", "order_ts", "city", "zone", "restaurant_id", "customer_id", "partner_id",
          "items", "order_value", "discount", "delivery_fee", "payment_method", "distance_km",
          "prep_time_min", "delivery_time_min", "is_raining", "status", "cancel_reason", "rating"]


def wpick(rng, pairs):
    items, weights = zip(*pairs)
    return rng.choices(items, weights=weights)[0]


def build_reference():
    """Create the restaurant and delivery-partner lists once (fixed seed)."""
    rng = random.Random(2025)
    REFERENCE.mkdir(parents=True, exist_ok=True)
    restaurants, rid = [], 0
    for city in CITIES:
        for _ in range(25):
            rid += 1
            cuisine = wpick(rng, CUISINES)
            restaurants.append({
                "restaurant_id": f"R{rid:03d}", "restaurant_name": f"{rng.choice(NAMES)} {rng.choice(SUFFIX)}",
                "city": city, "zone": rng.choice(ZONES[city]), "cuisine": cuisine,
                "avg_price": rng.choice([180, 220, 260, 300, 350, 420, 500]),
                "kitchen_speed": rng.choice(["fast", "normal", "normal", "normal", "slow"]),
                "onboarded_on": (date(2023, 1, 1) + timedelta(days=rng.randint(0, 700))).isoformat()})
    partners = [{"partner_id": f"DP{i:04d}", "city": rng.choice(CITIES),
                 "vehicle": rng.choice(["Bike", "Bike", "Bike", "Scooter", "EV Scooter"]),
                 "joined_on": (date(2023, 6, 1) + timedelta(days=rng.randint(0, 600))).isoformat()}
                for i in range(1, 241)]
    for name, rows in (("restaurants", restaurants), ("delivery_partners", partners)):
        with (REFERENCE / f"{name}.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    return restaurants, partners


def load_reference():
    if not (REFERENCE / "restaurants.csv").exists():
        return build_reference()
    with (REFERENCE / "restaurants.csv").open() as f:
        restaurants = list(csv.DictReader(f))
    with (REFERENCE / "delivery_partners.csv").open() as f:
        partners = list(csv.DictReader(f))
    return restaurants, partners


def hour_weight(h):
    # lunch peak 12-14, dinner peak 19-22, quiet early morning
    return {0: 2, 1: 1, 2: 0, 3: 0, 4: 0, 5: 0, 6: 1, 7: 2, 8: 3, 9: 3, 10: 4, 11: 6, 12: 10, 13: 10,
            14: 7, 15: 4, 16: 4, 17: 5, 18: 7, 19: 10, 20: 12, 21: 11, 22: 7, 23: 4}[h]


def generate_day(day: date):
    restaurants, partners = load_reference()
    rng = random.Random(day.toordinal())
    by_city = {c: [r for r in restaurants if r["city"] == c] for c in CITIES}
    partners_by_city = {c: [p for p in partners if p["city"] == c] for c in CITIES}

    days_since_start = (day - date(2025, 1, 1)).days
    growth = 1 + 0.30 * days_since_start / 365            # business grows ~30% a year
    weekend = 1.35 if day.weekday() >= 5 else 1.0
    festive = 1.25 if (day.month == 10 or (day.month == 11 and day.day < 15)) else 1.0
    monsoon = day.month in (6, 7, 8, 9)
    raining_today = monsoon and rng.random() < 0.55
    rain_boost = 1.2 if raining_today else 1.0
    n_orders = int(rng.gauss(110, 12) * growth * weekend * festive * rain_boost)

    rows = []
    for i in range(n_orders):
        city = rng.choices(CITIES, weights=[CITY_WEIGHT[c] for c in CITIES])[0]
        rest = rng.choice(by_city[city])
        hour = rng.choices(range(24), weights=[hour_weight(h) for h in range(24)])[0]
        ts = datetime(day.year, day.month, day.day, hour, rng.randint(0, 59), rng.randint(0, 59))
        rain_now = raining_today and rng.random() < 0.6
        items = rng.choices([1, 2, 3, 4, 5], weights=[30, 35, 18, 10, 7])[0]
        value = round(int(rest["avg_price"]) * items * rng.uniform(0.8, 1.25))
        discount = round(value * rng.choice([0, 0, 0, 0.1, 0.2, 0.3])) if rng.random() < 0.5 else 0
        distance = round(min(12, max(0.5, rng.gammavariate(2.2, 1.6))), 1)
        prep = max(5, round(rng.gauss({"fast": 12, "normal": 17, "slow": 26}[rest["kitchen_speed"]], 4)))
        peak = hour in (12, 13, 19, 20, 21)
        travel = distance * rng.uniform(2.6, 3.6) + (6 if peak else 2) + (9 if rain_now else 0)
        delivery_time = round(prep + travel + rng.uniform(2, 6))
        payment = wpick(rng, PAYMENTS)

        cancel_p = 0.02 + (0.05 if rest["kitchen_speed"] == "slow" else 0) + (0.03 if payment == "Cash on Delivery" else 0) \
            + (0.02 if rain_now else 0)
        status, reason, rating = "delivered", "", ""
        if rng.random() < cancel_p:
            status = "cancelled"
            reason = rng.choices(["Restaurant delay", "Customer cancelled", "No partner available", "Item out of stock"],
                                 weights=[45 if rest["kitchen_speed"] == "slow" else 20, 35, 25 if rain_now else 10, 10])[0]
            delivery_time = ""
        elif rng.random() < 0.6:
            late = delivery_time - 40
            base = 4.6 if late <= 0 else (3.9 if late <= 10 else 2.8)
            rating = min(5, max(1, round(rng.gauss(base, 0.7))))
        rows.append({
            "order_id": f"FD{day.strftime('%Y%m%d')}{i + 1:04d}", "order_ts": ts.isoformat(sep=" "),
            "city": city, "zone": rest["zone"], "restaurant_id": rest["restaurant_id"],
            "customer_id": f"C{rng.randint(1, int(6000 * growth)):05d}",
            "partner_id": rng.choice(partners_by_city[city])["partner_id"] if status == "delivered" else "",
            "items": items, "order_value": value, "discount": discount,
            "delivery_fee": 0 if value >= 499 else rng.choice([25, 30, 35, 40]),
            "payment_method": payment, "distance_km": distance, "prep_time_min": prep,
            "delivery_time_min": delivery_time, "is_raining": int(rain_now),
            "status": status, "cancel_reason": reason, "rating": rating})

    # ~0.5% broken rows, like a real source system
    for r in rng.sample(rows, k=max(1, len(rows) // 200)):
        problem = rng.choice(["duplicate", "negative_value", "missing_restaurant", "bad_rating", "huge_distance"])
        if problem == "duplicate":
            rows.append(dict(r))
        elif problem == "negative_value":
            r["order_value"] = -abs(r["order_value"])
        elif problem == "missing_restaurant":
            r["restaurant_id"] = ""
        elif problem == "bad_rating" and r["rating"] != "":
            r["rating"] = 7
        elif problem == "huge_distance":
            r["distance_km"] = 250.0
    rows.sort(key=lambda r: r["order_ts"])
    return rows


def write_day(day: date):
    rows = generate_day(day)
    out = RAW / f"{day:%Y}" / f"{day:%m}" / f"orders_{day.isoformat()}.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
    return out, len(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", help="one day, YYYY-MM-DD")
    ap.add_argument("--start"); ap.add_argument("--end")
    a = ap.parse_args()
    if a.date:
        days = [date.fromisoformat(a.date)]
    else:
        s, e = date.fromisoformat(a.start), date.fromisoformat(a.end)
        days = [s + timedelta(days=i) for i in range((e - s).days + 1)]
    load_reference()
    total = 0
    for d in days:
        _, n = write_day(d); total += n
    print(f"Extracted {total:,} raw rows for {len(days)} day(s)")


if __name__ == "__main__":
    main()
