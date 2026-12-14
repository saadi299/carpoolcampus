from datetime import time
from decimal import Decimal

import pytest
from django.core.management import call_command
from django.urls import reverse

from accounts.models import MemberProfile
from accounts.tests.factories import make_member, make_org
from timetables.models import ClassBlock

URL = "matching:list"


def setup_member(org, name, role, lat):
    m = make_member(org, name, role=role, home_lat=Decimal(lat), home_lng=Decimal("-79.4"))
    ClassBlock.objects.create(
        profile=m,
        course_code="C",
        weekday=0,
        start_time=time(9),
        end_time=time(12),
        campus=m.campus,
    )
    return m


@pytest.mark.django_db
def test_matches_ranked_with_privacy(client):
    org = make_org("uoft")
    me = setup_member(org, "me", "both", "43.70")
    setup_member(org, "far", "driver", "43.85")
    setup_member(org, "near", "driver", "43.71")
    client.force_login(me.user)
    html = client.get(reverse(URL)).content.decode()
    assert html.index("Near") < html.index("Far")
    assert "Shared days: Monday" in html
    assert "about 1 km away" in html
    assert "near@uoft.ca" not in html and "far@uoft.ca" not in html  # never show emails
    assert "1A4" not in html  # never show the full postal code


@pytest.mark.django_db
def test_other_organizations_never_appear(client):
    me = setup_member(make_org("uoft"), "me", "both", "43.70")
    setup_member(make_org("yorku"), "stranger", "driver", "43.70")
    client.force_login(me.user)
    html = client.get(reverse(URL)).content.decode()
    assert "Stranger" not in html
    assert 'data-testid="no-matches"' in html


@pytest.mark.django_db
def test_unverified_member_must_verify(client):
    me = make_member(make_org(), verified=False)
    client.force_login(me.user)
    response = client.get(reverse(URL))
    assert response.status_code == 403
    assert b'data-testid="verify-first"' in response.content


@pytest.mark.django_db
def test_demo_member_has_matches(client, settings):
    settings.DEBUG = True
    call_command("seed")
    me = MemberProfile.objects.get(user__username="demo.student1@ontariotechu.net")
    client.force_login(me.user)
    html = client.get(reverse(URL)).content.decode()
    assert 'data-testid="matches"' in html
    assert f'href="{reverse(URL)}"' in html
