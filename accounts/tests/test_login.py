import pytest
from django.urls import reverse

from accounts.tests.factories import make_member, make_org


@pytest.mark.django_db
def test_login_with_email_any_case(client):
    make_member(make_org("uoft"), username="sam")
    response = client.post(
        reverse("accounts:login"), {"username": "SAM@uoft.ca", "password": "pass-12345-word"}
    )
    assert response.status_code == 302
    html = client.get(reverse("core:home")).content.decode()
    assert "sam@uoft.ca" in html
    assert "Log out" in html


@pytest.mark.django_db
def test_wrong_password_shows_error(client):
    make_member(make_org("uoft"), username="sam")
    response = client.post(
        reverse("accounts:login"), {"username": "sam@uoft.ca", "password": "nope"}
    )
    assert response.status_code == 200
    assert b"Please enter a correct" in response.content


@pytest.mark.django_db
def test_logout_requires_post(client):
    member = make_member(make_org("uoft"), username="sam")
    client.force_login(member.user)
    assert client.get(reverse("accounts:logout")).status_code == 405
    response = client.post(reverse("accounts:logout"))
    assert response.status_code == 302
    assert not client.get(reverse("core:home")).wsgi_request.user.is_authenticated


@pytest.mark.django_db
def test_visitor_sees_log_in_link(client):
    html = client.get(reverse("core:home")).content.decode()
    assert f'href="{reverse("accounts:login")}"' in html
