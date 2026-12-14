from datetime import time

import pytest

from accounts.tests.factories import make_member, make_org
from matching.schedule import shared_days
from timetables.models import ClassBlock


def add(member, weekday, start, end):
    ClassBlock.objects.create(
        profile=member,
        course_code="C",
        weekday=weekday,
        start_time=time(*start),
        end_time=time(*end),
        campus=member.campus,
    )


@pytest.fixture
def pair():
    org = make_org()
    return make_member(org, "a"), make_member(org, "b")


@pytest.mark.django_db
def test_exact_match(pair):
    a, b = pair
    add(a, 0, (9, 0), (12, 0))
    add(b, 0, (9, 0), (12, 0))
    assert shared_days(a, b) == [0]


@pytest.mark.django_db
def test_within_tolerance(pair):
    a, b = pair
    add(a, 1, (9, 0), (15, 0))
    add(b, 1, (9, 30), (14, 40))
    assert shared_days(a, b) == [1]


@pytest.mark.django_db
def test_outside_tolerance_either_end(pair):
    a, b = pair
    add(a, 2, (9, 0), (15, 0))
    add(b, 2, (9, 31), (15, 0))
    add(a, 3, (9, 0), (15, 0))
    add(b, 3, (9, 0), (16, 0))
    assert shared_days(a, b) == []
    assert shared_days(a, b, tolerance_minutes=60) == [2, 3]


@pytest.mark.django_db
def test_no_classes_or_different_days(pair):
    a, b = pair
    assert shared_days(a, b) == []
    add(a, 0, (9, 0), (10, 0))
    add(b, 4, (9, 0), (10, 0))
    assert shared_days(a, b) == []
