import pytest
from django.urls import reverse

from accounts.tests.factories import make_member, make_org
from carpools.models import CarpoolRequest


def url(req, action):
    return reverse("carpools:respond", args=[req.pk, action])


@pytest.fixture
def scene():
    org = make_org("uoft")
    sender, receiver, outsider = (
        make_member(org, "sam"),
        make_member(org, "rae", role="driver"),
        make_member(org, "oz"),
    )
    return (
        sender,
        receiver,
        outsider,
        CarpoolRequest.objects.create(sender=sender, receiver=receiver),
    )


@pytest.mark.django_db
@pytest.mark.parametrize("action,status", [("accept", "accepted"), ("decline", "declined")])
def test_receiver_accepts_or_declines(client, scene, action, status):
    _, receiver, _, req = scene
    client.force_login(receiver.user)
    assert client.post(url(req, action)).status_code == 302
    req.refresh_from_db()
    assert req.status == status
    assert req.responded_at is not None


@pytest.mark.django_db
def test_sender_cancels(client, scene):
    sender, _, _, req = scene
    client.force_login(sender.user)
    client.post(url(req, "cancel"))
    req.refresh_from_db()
    assert req.status == "cancelled"


@pytest.mark.django_db
def test_wrong_side_or_outsider_gets_404(client, scene):
    sender, receiver, outsider, req = scene
    client.force_login(sender.user)
    assert client.post(url(req, "accept")).status_code == 404
    client.force_login(receiver.user)
    assert client.post(url(req, "cancel")).status_code == 404
    client.force_login(outsider.user)
    for action in ("accept", "decline", "cancel"):
        assert client.post(url(req, action)).status_code == 404
    req.refresh_from_db()
    assert req.status == "pending"


@pytest.mark.django_db
def test_only_pending_and_known_actions(client, scene):
    _, receiver, _, req = scene
    client.force_login(receiver.user)
    assert client.post(url(req, "explode")).status_code == 404
    client.post(url(req, "decline"))
    assert client.post(url(req, "accept")).status_code == 404
    assert client.get(url(req, "accept")).status_code == 405


@pytest.mark.django_db
def test_buttons_shown_for_pending(client, scene):
    _, receiver, _, req = scene
    client.force_login(receiver.user)
    html = client.get(reverse("carpools:inbox")).content.decode()
    assert url(req, "accept") in html and url(req, "decline") in html
