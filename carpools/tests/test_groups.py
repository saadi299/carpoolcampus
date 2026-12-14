import pytest
from django.urls import reverse

from accounts.tests.factories import make_member, make_org
from carpools.models import Carpool, CarpoolMember, CarpoolRequest


def accept(client, req):
    client.force_login(req.receiver.user)
    return client.post(reverse("carpools:respond", args=[req.pk, "accept"]), follow=True)


@pytest.fixture
def org():
    return make_org("uoft")


@pytest.mark.django_db
def test_accept_creates_carpool_with_receiver_driving(client, org):
    rider, driver = make_member(org, "rid", role="rider"), make_member(org, "drv", role="driver")
    req = CarpoolRequest.objects.create(sender=rider, receiver=driver)
    accept(client, req)
    carpool = Carpool.objects.get()
    assert carpool.driver == driver
    assert carpool.campus == driver.campus
    assert list(carpool.members.values_list("profile", flat=True)) == [rider.pk]
    req.refresh_from_db()
    assert req.status == "accepted"


@pytest.mark.django_db
def test_sender_drives_when_receiver_cannot(client, org):
    driver, rider = make_member(org, "drv", role="driver"), make_member(org, "rid", role="rider")
    accept(client, CarpoolRequest.objects.create(sender=driver, receiver=rider))
    assert Carpool.objects.get().driver == driver


@pytest.mark.django_db
def test_second_rider_joins_existing_carpool(client, org):
    driver = make_member(org, "drv", role="driver")
    for name in ("one", "two"):
        rider = make_member(org, name, role="rider")
        accept(client, CarpoolRequest.objects.create(sender=rider, receiver=driver))
    assert Carpool.objects.count() == 1
    assert CarpoolMember.objects.count() == 2


@pytest.mark.django_db
def test_refused_when_nobody_can_drive(client, org):
    a, b = make_member(org, "a", role="rider"), make_member(org, "b", role="rider")
    req = CarpoolRequest.objects.create(sender=a, receiver=b)
    response = accept(client, req)
    assert b"Neither of you can drive" in response.content
    req.refresh_from_db()
    assert req.status == "pending"
    assert not Carpool.objects.exists()
