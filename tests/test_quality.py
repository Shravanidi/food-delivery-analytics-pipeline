"""Tests for the data-quality rules. Run: pytest -q"""
import pandas as pd

from pipeline.quality import check


def make(**overrides):
    row = {"order_id": "FD1", "restaurant_id": "R001", "order_value": "500", "rating": "4",
           "distance_km": "3.2", "status": "delivered", "partner_id": "DP0001"}
    row.update(overrides)
    return row


def test_clean_row_passes():
    clean, bad, _ = check(pd.DataFrame([make()]))
    assert len(clean) == 1 and len(bad) == 0


def test_duplicate_is_quarantined_once():
    clean, bad, counts = check(pd.DataFrame([make(), make()]))
    assert len(clean) == 1 and counts["duplicate_order_id"] == 1


def test_each_rule_catches_its_problem():
    df = pd.DataFrame([
        make(order_id="A", restaurant_id=""),
        make(order_id="B", order_value="-120"),
        make(order_id="C", rating="7"),
        make(order_id="D", distance_km="250"),
        make(order_id="E", partner_id=""),
    ])
    clean, bad, counts = check(df)
    assert len(clean) == 0
    assert set(bad.failed_rule) == {"missing_restaurant", "non_positive_order_value", "rating_out_of_range",
                                    "distance_out_of_range", "delivered_without_partner"}


def test_missing_rating_is_allowed():
    clean, _, _ = check(pd.DataFrame([make(rating=None)]))
    assert len(clean) == 1


def test_cancelled_order_without_partner_is_allowed():
    clean, _, _ = check(pd.DataFrame([make(status="cancelled", partner_id="")]))
    assert len(clean) == 1
