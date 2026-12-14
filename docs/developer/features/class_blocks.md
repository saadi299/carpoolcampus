# Class blocks (timetable model)

Roadmap: 4.1

## What it does
`timetables.ClassBlock` is one recurring weekly class: member, course code,
weekday (0 = Monday … 6 = Sunday), start and end time, and campus.

## Rules (`clean()`)
- The class must end after it starts.
- The campus must belong to the member's own organization.

Blocks are ordered by weekday, then start time. Admin: **Timetables → Class blocks**.

## Files
`timetables/models.py`, `timetables/admin.py`, `timetables/migrations/0001_class_block.py`.

## Tests
`timetables/tests/test_models.py`.
