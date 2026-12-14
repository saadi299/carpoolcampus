# Distance between members

Roadmap: 5.2

## What it does
`matching/distance.py`:

| Function | Returns |
|---|---|
| `haversine_km(lat1, lng1, lat2, lng2)` | great-circle distance in km (accepts floats or Decimals) |
| `distance_between(a, b)` | km between two members' `home_lat/home_lng`, or `None` if either is unknown |

Distances are straight lines between approximate postal-code points: good enough
to rank matches, not a driving route.

## Tests
`matching/tests/test_distance.py` (Oshawa to Toronto is about 50 km).
