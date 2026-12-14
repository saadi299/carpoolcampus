from datetime import time

import pytest
from django.urls import reverse

from accounts.tests.factories import make_member, make_org
from timetables.models import ClassBlock
from timetables.views import group_by_weekday

URL = "timetables:timetable"


def add(member, weekday, code, start=9):
    return ClassBlock.objects.create(
        profile=member,
        course_code=code,
        weekday=weekday,
        start_time=time(start),
        end_time=time(start + 1),
        campus=member.campus,
    )


@pytest.mark.django_db
def test_anonymous_redirected(client):
    assert client.get(reverse(URL)).status_code == 302


@pytest.mark.django_db
def test_empty_state(client):
    member = make_member(make_org())
    client.force_login(member.user)
    assert b'data-testid="timetable-empty"' in client.get(reverse(URL)).content


@pytest.mark.django_db
def test_shows_only_own_classes_grouped(client):
    org = make_org()
    me, other = make_member(org, "me"), make_member(org, "other")
    add(me, 0, "MINE101")
    add(me, 2, "MINE202")
    add(other, 0, "THEIRS9")
    client.force_login(me.user)
    html = client.get(reverse(URL)).content.decode()
    assert "MINE101" in html and "MINE202" in html
    assert "THEIRS9" not in html
    assert html.index("Monday") < html.index("Wednesday")


@pytest.mark.django_db
def test_group_by_weekday_helper():
    member = make_member(make_org())
    blocks = [add(member, 3, "B"), add(member, 0, "A")]
    days = group_by_weekday(sorted(blocks, key=lambda b: b.weekday))
    assert [d["name"] for d in days] == ["Monday", "Thursday"]


@pytest.mark.django_db
def test_nav_link_for_members(client):
    member = make_member(make_org())
    client.force_login(member.user)
    assert f'href="{reverse(URL)}"'.encode() in client.get(reverse("core:home")).content
