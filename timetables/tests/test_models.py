from datetime import time

import pytest
from django.core.exceptions import ValidationError

from accounts.tests.factories import make_member, make_org
from timetables.models import ClassBlock


def block(member, weekday=0, start=(9, 0), end=(10, 30), campus=None, code="CSC209"):
    return ClassBlock(
        profile=member,
        course_code=code,
        weekday=weekday,
        start_time=time(*start),
        end_time=time(*end),
        campus=campus or member.campus,
    )


@pytest.mark.django_db
def test_valid_block_and_str():
    b = block(make_member(make_org()))
    b.full_clean()
    b.save()
    assert str(b) == "CSC209 Monday 09:00-10:30"


@pytest.mark.django_db
def test_end_must_be_after_start():
    with pytest.raises(ValidationError) as exc:
        block(make_member(make_org()), start=(11, 0), end=(10, 0)).full_clean()
    assert "end_time" in exc.value.message_dict


@pytest.mark.django_db
def test_campus_must_be_in_own_organization():
    member = make_member(make_org("uoft"))
    foreign = make_org("yorku").campuses.first()
    with pytest.raises(ValidationError) as exc:
        block(member, campus=foreign).full_clean()
    assert "campus" in exc.value.message_dict


@pytest.mark.django_db
def test_ordering_by_weekday_then_start():
    member = make_member(make_org())
    block(member, weekday=2, start=(9, 0), end=(10, 0)).save()
    block(member, weekday=0, start=(13, 0), end=(14, 0)).save()
    block(member, weekday=0, start=(8, 0), end=(9, 0)).save()
    order = [(b.weekday, b.start_time.hour) for b in ClassBlock.objects.all()]
    assert order == [(0, 8), (0, 13), (2, 9)]
