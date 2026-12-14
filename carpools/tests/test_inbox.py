import pytest
from django.urls import reverse

from accounts.tests.factories import make_member, make_org
from carpools.models import CarpoolRequest

URL = "carpools:inbox"


@pytest.fixture
def scene():
    org = make_org("uoft")
    ann, ben, cat = make_member(org, "ann"), make_member(org, "ben"), make_member(org, "cat")
    CarpoolRequest.objects.create(sender=ben, receiver=ann, message="from ben")
    CarpoolRequest.objects.create(sender=ann, receiver=cat, message="ann to cat")
    CarpoolRequest.objects.create(sender=cat, receiver=ben, message="private cat ben")
    return ann, ben, cat


@pytest.mark.django_db
def test_received_tab(client, scene):
    ann, *_ = scene
    client.force_login(ann.user)
    html = client.get(reverse(URL)).content.decode()
    assert "From Ben" in html and "from ben" in html
    assert "ann to cat" not in html
    assert "private cat ben" not in html


@pytest.mark.django_db
def test_sent_tab(client, scene):
    ann, *_ = scene
    client.force_login(ann.user)
    html = client.get(reverse(URL) + "?tab=sent").content.decode()
    assert "To Cat" in html and "ann to cat" in html
    assert "from ben" not in html


@pytest.mark.django_db
def test_badge_counts_pending_received(client, scene):
    ann, ben, _ = scene
    client.force_login(ann.user)
    html = client.get(reverse("core:home")).content.decode()
    assert 'data-testid="request-badge">1<' in html
    CarpoolRequest.objects.filter(receiver=ann).update(status="declined")
    assert b"request-badge" not in client.get(reverse("core:home")).content


@pytest.mark.django_db
def test_login_required(client):
    assert client.get(reverse(URL)).status_code == 302
