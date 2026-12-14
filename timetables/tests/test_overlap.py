from datetime import time

import pytest
from django.core.exceptions import ValidationError

from accounts.tests.factories import make_member, make_org
from timetables.models import ClassBlock


def block(member, start, end, weekday=0):
    return ClassBlock(
        profile=member,
        course_code="X1",
        weekday=weekday,
        start_time=time(*start),
        end_time=time(*end),
        campus=member.campus,
    )


@pytest.fixture
def member_with_class():
    member = make_member(make_org())
    existing = block(member, (9, 0), (10, 30))
    existing.save()
    return member, existing


@pytest.mark.django_db
def test_overlap_rejected(member_with_class):
    member, _ = member_with_class
    with pytest.raises(ValidationError) as exc:
        block(member, (10, 0), (11, 0)).full_clean()
    assert "overlaps" in str(exc.value)


@pytest.mark.django_db
def test_touching_is_allowed(member_with_class):
    member, _ = member_with_class
    block(member, (10, 30), (12, 0)).full_clean()
    block(member, (8, 0), (9, 0)).full_clean()


@pytest.mark.django_db
def test_other_day_and_other_member_allowed(member_with_class):
    member, _ = member_with_class
    block(member, (9, 0), (10, 0), weekday=1).full_clean()
    other = make_member(member.organization, "other")
    block(other, (9, 0), (10, 0)).full_clean()


@pytest.mark.django_db
def test_editing_does_not_clash_with_itself(member_with_class):
    _, existing = member_with_class
    existing.end_time = time(11, 0)
    existing.full_clean()
