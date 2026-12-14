import pytest
from django.urls import reverse

from accounts.tests.factories import make_member, make_org

URL = "accounts:profile_edit"


@pytest.mark.django_db
def test_update_profile(client):
    org = make_org("uoft", campuses=2)
    member = make_member(org)
    client.force_login(member.user)
    second = org.campuses.order_by("name").last()
    response = client.post(
        reverse(URL), {"campus": second.pk, "role": "driver", "home_postal_code": "l1g0c5"}
    )
    assert response.status_code == 302
    member.refresh_from_db()
    assert member.campus == second
    assert member.role == "driver"
    assert member.home_postal_code == "L1G 0C5"


@pytest.mark.django_db
def test_invalid_postal_code(client):
    member = make_member(make_org())
    client.force_login(member.user)
    response = client.post(
        reverse(URL),
        {"campus": member.campus.pk, "role": "rider", "home_postal_code": "Z9Z 9Z9"},
    )
    assert response.status_code == 200
    member.refresh_from_db()
    assert member.home_postal_code == "M1C 1A4"


@pytest.mark.django_db
def test_other_organization_campus_rejected(client):
    member = make_member(make_org("uoft"))
    foreign = make_org("yorku").campuses.first()
    client.force_login(member.user)
    page = client.get(reverse(URL)).content.decode()
    assert f'value="{foreign.pk}"' not in page
    response = client.post(
        reverse(URL), {"campus": foreign.pk, "role": "rider", "home_postal_code": "M1C 1A4"}
    )
    assert response.status_code == 200
    member.refresh_from_db()
    assert member.campus.organization.code == "uoft"


@pytest.mark.django_db
def test_login_required(client):
    assert client.get(reverse(URL)).status_code == 302
