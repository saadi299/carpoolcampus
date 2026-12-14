# Demo home locations (seed)

Roadmap: 5.3

## What it does
`matching.demo.seed_demo_home_locations` (a `seed` step) gives every demo member
without a location a home point 2–20 km from their campus in a random direction,
using `offset_point()` (the standard destination-point formula). No internet is
used, and `random.Random(2026)` makes it the same everywhere. Members who already
have a location keep it.

## Tests
`matching/tests/test_demo_seed.py`: the offset formula, every demo member within
25 km of their campus, and the second run changes nothing.
