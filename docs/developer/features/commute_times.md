# Daily commute times

Roadmap: 4.8

## What it does
`timetables.services` turns classes into commute days:

| Function | Returns |
|---|---|
| `commute_days(blocks)` | `{weekday: CommuteDay(arrive, leave)}` from any iterable of classes (no queries) |
| `commute_times(profile)` | the same, reading the member's classes from the database |

`arrive` is the first class's start and `leave` the last class's end; days without
classes are omitted. **My timetable** shows a "Your commute" summary. Matching
uses `commute_days` with prefetched classes.

## Tests
`timetables/tests/test_services.py`.
