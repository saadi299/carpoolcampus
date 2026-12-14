from datetime import time
from decimal import Decimal

import pytest

from accounts.tests.factories import make_member, make_org
from matching.services import ranked_matches, score_from, score_match
from timetables.models import ClassBlock


def test_score_edges():
    assert score_from([], None) == 0
    assert score_from([0, 1, 2, 3, 4], 0) == 100
    assert score_from([0], None) == 12
    assert score_from([], 12.5) == 20
    assert score_from([], 30) == 0
    assert score_from([0, 1, 2, 3, 4, 5, 6], 25) == 60


def add(member, weekday, start=9, end=15):
    ClassBlock.objects.create(
        profile=member,
        course_code="C",
        weekday=weekday,
        start_time=time(start),
        end_time=time(end),
        campus=member.campus,
    )


def at(member, lat, lng):
    member.home_lat, member.home_lng = Decimal(lat), Decimal(lng)
    member.save()
    return member


@pytest.fixture
def scene():
    org = make_org()
    me = at(make_member(org, "me", role="both"), "43.700000", "-79.400000")
    near = at(make_member(org, "near", role="driver"), "43.710000", "-79.400000")
    far = at(make_member(org, "far", role="driver"), "43.900000", "-79.400000")
    none = make_member(org, "none", role="driver")  # no schedule, no location
    for d in (0, 1, 2):
        add(me, d)
        add(near, d)
        add(far, d)
    add(none, 4)
    return me, near, far, none


@pytest.mark.django_db
def test_score_match(scene):
    me, near, far, _ = scene
    assert score_match(me, near) > score_match(me, far)
    assert score_match(me, near) == 36 + round(40 * (1 - 1.112 / 25))


@pytest.mark.django_db
def test_ranked_matches_order_and_zero_dropped(scene):
    me, near, far, none = scene
    matches = ranked_matches(me)
    assert [m.profile for m in matches] == [near, far]
    assert matches[0].shared_day_names == ["Monday", "Tuesday", "Wednesday"]
    assert matches[0].distance_km == pytest.approx(1.11, abs=0.01)
    assert none not in [m.profile for m in matches]


@pytest.mark.django_db
def test_limit(scene):
    me, *_ = scene
    assert len(ranked_matches(me, limit=1)) == 1
