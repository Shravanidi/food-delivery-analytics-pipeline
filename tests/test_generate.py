"""The simulated source must be repeatable: the same day always gives the same data."""
from datetime import date

from pipeline.generate import generate_day


def test_same_day_same_data():
    assert generate_day(date(2025, 3, 1)) == generate_day(date(2025, 3, 1))


def test_weekend_busier_than_weekday_on_average():
    weekdays = [len(generate_day(date(2025, 3, d))) for d in (3, 4, 5, 6, 7)]
    weekends = [len(generate_day(date(2025, 3, d))) for d in (1, 2, 8, 9)]
    assert sum(weekends) / len(weekends) > sum(weekdays) / len(weekdays)
