# Add a class

Roadmap: 4.3

## What it does
`/timetable/add/` (`timetables:add`) adds a class for the logged-in member with
`timetables.forms.ClassBlockForm`: course code (normalised to upper case), weekday,
start, end and campus.

## Rules
- The form sets `instance.profile` to the member before validation, so the
  model's `clean()` checks end-after-start and campus ownership.
- The campus list only contains the member's organization's campuses and defaults
  to the member's campus.

## Tests
`timetables/tests/test_add.py`.
