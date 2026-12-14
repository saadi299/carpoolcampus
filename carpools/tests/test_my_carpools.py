from datetime import time

import pytest
from django.urls import reverse

from accounts.tests.factories import make_member, make_org
from carpools.models import Carpool, CarpoolMember
from carpools.services import shared_weekdays
from timetables.models import ClassBlock

URL = "carpools:list"


def classes(member, days):
    for d in days:
        ClassBlock.objects.create(
            profile=member,
            course_code="C",
            weekday=d,
            start_time=time(9),
            end_time=time(15),
            campus=member.campus,
        )


@pytest.fixture
def scene():
    org = make_org("uoft")
    drv = make_member(org, "dana", role="driver")
    r1, r2 = make_member(org, "rio"), make_member(org, "ravi")
    outsider = make_member(org, "otto")
    classes(drv, [0, 1, 2])
    classes(r1, [0, 1])
    classes(r2, [1, 2])
    carpool = Carpool.objects.create(driver=drv, campus=drv.campus)
    CarpoolMember.objects.create(carpool=carpool, profile=r1)
    CarpoolMember.objects.create(carpool=carpool, profile=r2)
    return drv, r1, r2, outsider, carpool


@pytest.mark.django_db
def test_shared_weekdays_is_common_to_everyone(scene):
    *_, carpool = scene
    assert shared_weekdays(carpool) == [1]


@pytest.mark.django_db
def test_rider_sees_carpool(client, scene):
    _, r1, *_ = scene
    client.force_login(r1.user)
    html = client.get(reverse(URL)).content.decode()
    assert "You ride" in html and "Driver: Dana" in html
    assert "Rio, Ravi" in html
    assert "Days everyone shares: Tuesday" in html


@pytest.mark.django_db
def test_driver_sees_carpool(client, scene):
    drv, *_ = scene
    client.force_login(drv.user)
    assert b"You drive" in client.get(reverse(URL)).content


@pytest.mark.django_db
def test_non_member_sees_nothing(client, scene):
    *_, outsider, _ = scene
    client.force_login(outsider.user)
    html = client.get(reverse(URL)).content.decode()
    assert 'data-testid="no-carpools"' in html
    assert "Dana" not in html


@pytest.mark.django_db
def test_nav_link(client, scene):
    drv, *_ = scene
    client.force_login(drv.user)
    assert f'href="{reverse(URL)}"'.encode() in client.get(reverse("core:home")).content
