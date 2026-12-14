"""Which weekdays two members could share a ride, based on their timetables."""

from datetime import datetime, time

from timetables.services import CommuteDay, commute_times

DEFAULT_TOLERANCE_MINUTES = 30


def _minutes_apart(a: time, b: time) -> float:
    day = datetime(2000, 1, 3)
    return abs((datetime.combine(day, a) - datetime.combine(day, b)).total_seconds()) / 60


def shared_days_from(
    days_a: dict[int, CommuteDay],
    days_b: dict[int, CommuteDay],
    tolerance_minutes: int = DEFAULT_TOLERANCE_MINUTES,
) -> list[int]:
    """Weekdays where both arrive within the tolerance AND both leave within it."""
    shared = []
    for weekday in sorted(days_a.keys() & days_b.keys()):
        a, b = days_a[weekday], days_b[weekday]
        if (
            _minutes_apart(a.arrive, b.arrive) <= tolerance_minutes
            and _minutes_apart(a.leave, b.leave) <= tolerance_minutes
        ):
            shared.append(weekday)
    return shared


def shared_days(
    profile_a, profile_b, tolerance_minutes: int = DEFAULT_TOLERANCE_MINUTES
) -> list[int]:
    """Shared commute weekdays for two members (reads both timetables)."""
    return shared_days_from(commute_times(profile_a), commute_times(profile_b), tolerance_minutes)
