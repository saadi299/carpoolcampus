"""Timetable calculations used by the timetable page and by matching."""

from collections.abc import Iterable
from dataclasses import dataclass
from datetime import time

from timetables.models import ClassBlock

WEEKDAY_NAMES = dict(ClassBlock.WEEKDAYS)


@dataclass(frozen=True)
class CommuteDay:
    weekday: int
    arrive: time  # start of the first class
    leave: time  # end of the last class

    @property
    def name(self) -> str:
        return WEEKDAY_NAMES[self.weekday]


def commute_days(blocks: Iterable[ClassBlock]) -> dict[int, CommuteDay]:
    """Arrival and departure per weekday from a member's classes (days without classes omitted)."""
    days: dict[int, CommuteDay] = {}
    for b in blocks:
        current = days.get(b.weekday)
        if current is None:
            days[b.weekday] = CommuteDay(b.weekday, b.start_time, b.end_time)
        else:
            days[b.weekday] = CommuteDay(
                b.weekday, min(current.arrive, b.start_time), max(current.leave, b.end_time)
            )
    return dict(sorted(days.items()))


def commute_times(profile) -> dict[int, CommuteDay]:
    """Commute days for one member, read from the database."""
    return commute_days(ClassBlock.objects.filter(profile=profile))
