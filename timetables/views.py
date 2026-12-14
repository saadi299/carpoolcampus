"""Pages for managing your own weekly timetable."""

from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render

from accounts.permissions import profile_required
from timetables.forms import ClassBlockForm
from timetables.models import ClassBlock


def group_by_weekday(blocks) -> list[dict]:
    """[{'weekday': 0, 'name': 'Monday', 'classes': [...]}, ...] for days that have classes."""
    days: dict[int, dict] = {}
    for b in blocks:
        days.setdefault(
            b.weekday, {"weekday": b.weekday, "name": b.get_weekday_display(), "classes": []}
        )
        days[b.weekday]["classes"].append(b)
    return [days[k] for k in sorted(days)]


@profile_required
def timetable(request: HttpRequest) -> HttpResponse:
    """The member's own classes, grouped by weekday."""
    blocks = ClassBlock.objects.filter(profile=request.member).select_related("campus")
    return render(
        request,
        "timetables/timetable.html",
        {"days": group_by_weekday(blocks), "has_classes": bool(blocks)},
    )


@profile_required
def add_class(request: HttpRequest) -> HttpResponse:
    form = ClassBlockForm(request.POST or None, member=request.member)
    if request.method == "POST" and form.is_valid():
        block = form.save()
        messages.success(request, f"Added {block.course_code} on {block.get_weekday_display()}.")
        return redirect("timetables:timetable")
    return render(request, "timetables/class_form.html", {"form": form, "title": "Add a class"})
