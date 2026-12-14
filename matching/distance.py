"""Straight-line distances between members' approximate home locations."""

from math import asin, cos, radians, sin, sqrt

EARTH_RADIUS_KM = 6371.0088


def haversine_km(lat1, lng1, lat2, lng2) -> float:
    """Great-circle distance in kilometres between two points."""
    lat1, lng1, lat2, lng2 = (radians(float(v)) for v in (lat1, lng1, lat2, lng2))
    a = sin((lat2 - lat1) / 2) ** 2 + cos(lat1) * cos(lat2) * sin((lng2 - lng1) / 2) ** 2
    return 2 * EARTH_RADIUS_KM * asin(sqrt(a))


def distance_between(a, b) -> float | None:
    """Kilometres between two members' homes, or None if either location is unknown."""
    if None in (a.home_lat, a.home_lng, b.home_lat, b.home_lng):
        return None
    return haversine_km(a.home_lat, a.home_lng, b.home_lat, b.home_lng)
