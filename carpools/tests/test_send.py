import pytest
from django.urls import reverse

from accounts.tests.factories import make_member, make_org
from carpools.models import CarpoolRequest


def url(profile):
    return reverse("carpools:send_request", args=[profile.pk])


@pytest.fixture
def pair():
    org = make_org("uoft")
    return make_member(org, "rider", role="rider"), make_member(org, "driver", role="driver")


@pytest.mark.django_db
def test_send_request(client, pair):
    rider, driver = pair
    client.force_login(rider.user)
    response = client.post(url(driver), {"message": "  Mondays at 9?  "})
    assert response.status_code == 302
    req = CarpoolRequest.objects.get()
    assert (req.sender, req.receiver, req.message) == (rider, driver, "Mondays at 9?")


@pytest.mark.django_db
def test_duplicate_shows_message_and_creates_nothing(client, pair):
    rider, driver = pair
    CarpoolRequest.objects.create(sender=driver, receiver=rider)
    client.force_login(rider.user)
    response = client.post(url(driver), follow=True)
    assert b"already have a pending request" in response.content
    assert CarpoolRequest.objects.count() == 1


@pytest.mark.django_db
def test_non_candidates_404(client, pair):
    rider, _ = pair
    other_rider = make_member(rider.organization, "other", role="rider")
    stranger = make_member(make_org("yorku"), "stranger", role="driver")
    client.force_login(rider.user)
    assert client.post(url(other_rider)).status_code == 404
    assert client.post(url(stranger)).status_code == 404
    assert client.post(url(rider)).status_code == 404
    assert not CarpoolRequest.objects.exists()


@pytest.mark.django_db
def test_get_not_allowed_and_unverified_blocked(client, pair):
    rider, driver = pair
    client.force_login(rider.user)
    assert client.get(url(driver)).status_code == 405
    rider.is_verified = False
    rider.save()
    assert client.post(url(driver)).status_code == 404
