import pytest
from django.urls import reverse

from accounts.tests.factories import make_member, make_org


@pytest.mark.django_db
def test_anonymous_redirected_to_login(client):
    response = client.get(reverse("accounts:profile"))
    assert response.status_code == 302
    assert reverse("accounts:login") in response.url


@pytest.mark.django_db
def test_profile_shows_postal_area_only(client):
    member = make_member(make_org("uoft"), username="lee", postal="M1C 1A4")
    client.force_login(member.user)
    html = client.get(reverse("accounts:profile")).content.decode()
    assert "M1C" in html
    assert "1A4" not in html
    assert "UOFT" in html
    assert "Email confirmed" in html


@pytest.mark.django_db
def test_user_without_profile_gets_404(client, django_user_model):
    admin = django_user_model.objects.create_superuser("root", "root@example.com", "x-pass-1234")
    client.force_login(admin)
    assert client.get(reverse("accounts:profile")).status_code == 404
    assert client.get(reverse("core:home")).status_code == 200


@pytest.mark.django_db
def test_header_links_to_profile(client):
    member = make_member(make_org())
    client.force_login(member.user)
    html = client.get(reverse("core:home")).content.decode()
    assert f'href="{reverse("accounts:profile")}"' in html
