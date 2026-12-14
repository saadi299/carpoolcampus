"""Who a member can be matched with, always inside their own organization."""

from dataclasses import dataclass, field

from django.db.models import QuerySet

from accounts.models import MemberProfile
from accounts.permissions import for_organization
from matching.distance import distance_between
from matching.schedule import shared_days, shared_days_from
from timetables.services import WEEKDAY_NAMES, commute_days

COMPATIBLE_ROLES = {
    MemberProfile.ROLE_RIDER: [MemberProfile.ROLE_DRIVER, MemberProfile.ROLE_BOTH],
    MemberProfile.ROLE_DRIVER: [MemberProfile.ROLE_RIDER, MemberProfile.ROLE_BOTH],
    MemberProfile.ROLE_BOTH: [
        MemberProfile.ROLE_RIDER,
        MemberProfile.ROLE_DRIVER,
        MemberProfile.ROLE_BOTH,
    ],
}


def candidates_for(profile: MemberProfile) -> QuerySet[MemberProfile]:
    """Verified members of the same organization and campus with a compatible role."""
    if profile.campus_id is None:
        return MemberProfile.objects.none()
    qs = for_organization(MemberProfile.objects.all(), profile.organization)
    return (
        qs.filter(
            campus_id=profile.campus_id,
            is_verified=True,
            role__in=COMPATIBLE_ROLES[profile.role],
        )
        .exclude(pk=profile.pk)
        .select_related("user", "campus")
    )


MAX_DISTANCE_KM = 25
SCHEDULE_POINTS_PER_DAY = 12  # 5 shared days = 60 points
DISTANCE_POINTS = 40


@dataclass
class Match:
    """One ranked match: the other member plus why they fit."""

    profile: MemberProfile
    score: int
    distance_km: float | None
    shared_days: list[int] = field(default_factory=list)

    @property
    def shared_day_names(self) -> list[str]:
        return [WEEKDAY_NAMES[d] for d in self.shared_days]


def score_from(shared: list[int], distance_km: float | None) -> int:
    """0-100: up to 60 for shared days (12 each) and up to 40 for closeness."""
    schedule = min(len(shared), 5) * SCHEDULE_POINTS_PER_DAY
    if distance_km is None:
        closeness = 0.0
    else:
        closeness = DISTANCE_POINTS * max(0.0, 1 - distance_km / MAX_DISTANCE_KM)
    return round(schedule + closeness)


def score_match(a: MemberProfile, b: MemberProfile) -> int:
    return score_from(shared_days(a, b), distance_between(a, b))


def ranked_matches(profile: MemberProfile, limit: int = 20) -> list[Match]:
    """Best candidates first; zero scores dropped. Two queries plus one for the member."""
    mine = commute_days(profile.classes.all())
    results = []
    for other in candidates_for(profile).prefetch_related("classes"):
        shared = shared_days_from(mine, commute_days(other.classes.all()))
        km = distance_between(profile, other)
        score = score_from(shared, km)
        if score > 0:
            results.append(Match(other, score, km, shared))
    results.sort(
        key=lambda m: (-m.score, m.distance_km if m.distance_km is not None else 1e9, m.profile.pk)
    )
    return results[:limit]
