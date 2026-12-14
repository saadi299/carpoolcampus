from datetime import time

import pytest
from django.urls import reverse

from accounts.tests.factories import make_member, make_org
from timetables.models import ClassBlock


@pytest.fixture
def setup():
    org = make_org()
    owner, stranger = make_member(org, "owner"), make_member(org, "stranger")
    block = ClassBlock.objects.create(
        profile=owner,
        course_code="MATH101",
        weekday=0,
        start_time=time(9),
        end_time=time(10),
        campus=owner.campus,
    )
    return owner, stranger, block


@pytest.mark.django_db
def test_owner_can_edit(client, setup):
    owner, _, block = setup
    client.force_login(owner.user)
    response = client.post(
        reverse("timetables:edit", args=[block.pk]),
        {
            "course_code": "MATH102",
            "weekday": 3,
            "start_time": "13:00",
            "end_time": "14:30",
            "campus": owner.campus.pk,
        },
    )
    assert response.status_code == 302
    block.refresh_from_db()
    assert (block.course_code, block.weekday) == ("MATH102", 3)


@pytest.mark.django_db
def test_owner_can_delete_after_confirmation(client, setup):
    owner, _, block = setup
    client.force_login(owner.user)
    url = reverse("timetables:delete", args=[block.pk])
    assert b"Delete this class?" in client.get(url).content
    assert ClassBlock.objects.exists()
    client.post(url)
    assert not ClassBlock.objects.exists()


@pytest.mark.django_db
def test_others_get_404(client, setup):
    _, stranger, block = setup
    client.force_login(stranger.user)
    assert client.get(reverse("timetables:edit", args=[block.pk])).status_code == 404
    assert client.post(reverse("timetables:delete", args=[block.pk])).status_code == 404
    assert ClassBlock.objects.filter(pk=block.pk).exists()
