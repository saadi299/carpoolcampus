from decimal import Decimal
from types import SimpleNamespace

import pytest

from matching.distance import distance_between, haversine_km

OSHAWA = (43.8971, -78.8658)
TORONTO = (43.6532, -79.3832)


def home(lat, lng):
    return SimpleNamespace(home_lat=lat, home_lng=lng)


def test_oshawa_to_toronto_is_about_50_km():
    km = haversine_km(*OSHAWA, *TORONTO)
    assert 45 < km < 55


def test_same_point_is_zero_and_symmetric():
    assert haversine_km(*OSHAWA, *OSHAWA) == pytest.approx(0)
    assert haversine_km(*OSHAWA, *TORONTO) == pytest.approx(haversine_km(*TORONTO, *OSHAWA))


def test_decimals_accepted():
    a = home(Decimal("43.897100"), Decimal("-78.865800"))
    b = home(Decimal("43.653200"), Decimal("-79.383200"))
    assert 45 < distance_between(a, b) < 55


def test_missing_location_is_none():
    assert distance_between(home(None, None), home(43.6, -79.3)) is None
    assert distance_between(home(43.6, -79.3), home(43.6, None)) is None
