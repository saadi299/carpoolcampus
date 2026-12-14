# Prevent overlapping classes

Roadmap: 4.6

## What it does
`ClassBlock.clean()` now rejects a class that overlaps another class of the same
member on the same weekday, with an error naming the clashing class.

## Rule
Two classes overlap when `start < other.end and end > other.start`. Touching
classes (09:00–10:30 and 10:30–12:00) are allowed. `ClassBlock.overlapping()`
excludes the class itself, so editing a class never clashes with its old version.
The add and edit forms show the error automatically.

## Tests
`timetables/tests/test_overlap.py`.
