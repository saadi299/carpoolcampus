# Shared commute days

Roadmap: 5.4

## What it does
`matching/schedule.py`:

| Function | Returns |
|---|---|
| `shared_days_from(days_a, days_b, tolerance_minutes=30)` | weekdays (0 = Monday) both can share, from two `commute_days` results (no queries) |
| `shared_days(a, b, tolerance_minutes=30)` | the same for two members, reading their timetables |

A weekday counts only when **both** arrive within the tolerance of each other
**and** both leave within it.

## Tests
`matching/tests/test_schedule.py`: exact, within, outside tolerance (each end),
no classes, different days.
