import pytest
from django.urls import reverse

from accounts.tests.factories import make_member, make_org
from timetables.models import ClassBlock

URL = "timetables:add"


def data(campus, **kw):
    base = {
        "course_code": "sofe 3980u",
        "weekday": 1,
        "start_time": "09:10",
        "end_time": "11:00",
        "campus": campus.pk,
    }
    base.update(kw)
    return base


@pytest.mark.django_db
def test_add_class(client):
    member = make_member(make_org())
    client.force_login(member.user)
    page = client.get(reverse(URL)).content.decode()
    assert f'value="{member.campus.pk}" selected' in page
    response = client.post(reverse(URL), data(member.campus))
    assert response.status_code == 302
    block = ClassBlock.objects.get()
    assert block.profile == member
    assert block.course_code == "SOFE 3980U"


@pytest.mark.django_db
def test_end_before_start_rejected(client):
    member = make_member(make_org())
    client.force_login(member.user)
    response = client.post(reverse(URL), data(member.campus, end_time="08:00"))
    assert response.status_code == 200
    assert b"must end after it starts" in response.content
    assert not ClassBlock.objects.exists()


@pytest.mark.django_db
def test_other_organization_campus_rejected(client):
    member = make_member(make_org("uoft"))
    foreign = make_org("yorku").campuses.first()
    client.force_login(member.user)
    response = client.post(reverse(URL), data(foreign))
    assert response.status_code == 200
    assert not ClassBlock.objects.exists()
