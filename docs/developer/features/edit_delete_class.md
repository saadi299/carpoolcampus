# Edit and delete a class

Roadmap: 4.4

## What it does
- `/timetable/<id>/edit/` (`timetables:edit`) reuses `ClassBlockForm`.
- `/timetable/<id>/delete/` (`timetables:delete`) shows a confirmation page on GET
  and deletes on POST.
- Each class on **My timetable** has Edit and Delete links.

## Privacy
Both views load the class with `get_object_or_404(ClassBlock, pk=pk,
profile=request.member)`, so anyone else's class is a 404.

## Tests
`timetables/tests/test_edit_delete.py`.
