from decimal import Decimal

import pytest
from django.urls import reverse

from organizations.models import Campus, EmailDomain, Organization


def make_org(code, name, province="ON", active=True, campuses=1):
    org = Organization.objects.create(code=code, name=name, province=province, is_active=active)
    EmailDomain.objects.create(organization=org, domain=f"{code}.ca")
    for i in range(campuses):
        Campus.objects.create(
            organization=org,
            name=f"Campus {i}",
            address=f"{i + 1} Main St",
            postal_code="M5S 1A1",
            lat=Decimal("43.66"),
            lng=Decimal("-79.39"),
        )
    return org


@pytest.mark.django_db
def test_list_shows_active_organizations(client):
    make_org("uoft", "University of Toronto", campuses=3)
    response = client.get(reverse("organizations:list"))
    assert response.status_code == 200
    html = response.content.decode()
    assert "University of Toronto" in html
    assert "@uoft.ca" in html
    assert "3 campuses" in html


@pytest.mark.django_db
def test_list_links_to_organization_detail(client):
    org = make_org("uoft", "University of Toronto")
    response = client.get(reverse("organizations:list"))
    assert response.status_code == 200
    html = response.content.decode()
    detail_url = reverse("organizations:detail", kwargs={"code": org.code})
    assert f'href="{detail_url}"' in html


@pytest.mark.django_db
def test_list_hides_inactive_organizations(client):
    make_org("live", "Live University")
    make_org("gone", "Closed College", active=False)
    html = client.get(reverse("organizations:list")).content.decode()
    assert "Live University" in html
    assert "Closed College" not in html


@pytest.mark.django_db
def test_list_query_count_is_constant(client, django_assert_max_num_queries):
    for i in range(6):
        make_org(f"org{i}", f"Org {i}", campuses=2)
    with django_assert_max_num_queries(4):
        client.get(reverse("organizations:list"))


@pytest.mark.django_db
def test_nav_links_to_organizations(client):
    html = client.get(reverse("core:home")).content.decode()
    assert f'href="{reverse("organizations:list")}"' in html


@pytest.mark.django_db
def test_search_by_name_case_insensitive(client):
    make_org("uoft", "University of Toronto")
    make_org("mcgill", "McGill University", province="QC")

    response = client.get(reverse("organizations:list"), {"q": "toronto"})
    assert response.status_code == 200
    html = response.content.decode()
    assert "University of Toronto" in html
    assert "McGill University" not in html


@pytest.mark.django_db
def test_search_by_code_case_insensitive(client):
    make_org("ubc", "The University of British Columbia", province="BC")
    make_org("york", "York University", province="ON")

    response = client.get(reverse("organizations:list"), {"q": "UBC"})
    assert response.status_code == 200
    html = response.content.decode()
    assert "The University of British Columbia" in html
    assert "York University" not in html


@pytest.mark.django_db
def test_filter_by_province(client):
    make_org("uoft", "University of Toronto", province="ON")
    make_org("mcgill", "McGill University", province="QC")
    make_org("ubc", "The University of British Columbia", province="BC")

    response = client.get(reverse("organizations:list"), {"province": "QC"})
    assert response.status_code == 200
    html = response.content.decode()
    assert "McGill University" in html
    assert "University of Toronto" not in html
    assert "The University of British Columbia" not in html


@pytest.mark.django_db
def test_search_and_filter_combined(client):
    make_org("ontario-tech", "Ontario Tech University", province="ON")
    make_org("uottawa", "University of Ottawa", province="ON")
    make_org("concordia", "Concordia University", province="QC")

    response = client.get(reverse("organizations:list"), {"q": "tech", "province": "ON"})
    assert response.status_code == 200
    html = response.content.decode()
    assert "Ontario Tech University" in html
    assert "University of Ottawa" not in html
    assert "Concordia University" not in html


@pytest.mark.django_db
def test_empty_results_shows_empty_message(client):
    make_org("uoft", "University of Toronto", province="ON")

    response = client.get(reverse("organizations:list"), {"q": "nonexistent"})
    assert response.status_code == 200
    html = response.content.decode()
    assert "No organizations match" in html
    assert "University of Toronto" not in html


@pytest.mark.django_db
def test_search_form_retains_submitted_values(client):
    make_org("uoft", "University of Toronto", province="ON")

    response = client.get(reverse("organizations:list"), {"q": "toronto", "province": "ON"})
    assert response.status_code == 200
    html = response.content.decode()
    assert 'value="toronto"' in html
    assert '<option value="ON" selected>' in html


@pytest.mark.django_db
def test_detail_shows_active_organization_campuses_and_domains(client):
    org = make_org("uoft", "University of Toronto", campuses=2)
    EmailDomain.objects.create(organization=org, domain="mail.utoronto.ca")

    url = reverse("organizations:detail", kwargs={"code": "uoft"})
    response = client.get(url)
    assert response.status_code == 200
    html = response.content.decode()

    assert "University of Toronto" in html
    assert "@uoft.ca" in html
    assert "@mail.utoronto.ca" in html
    assert "Campus 0" in html
    assert "1 Main St" in html
    assert "Campus 1" in html
    assert "2 Main St" in html
    assert "M5S 1A1" in html


@pytest.mark.django_db
def test_detail_unknown_code_returns_404(client):
    url = reverse("organizations:detail", kwargs={"code": "doesnotexist"})
    response = client.get(url)
    assert response.status_code == 404


@pytest.mark.django_db
def test_detail_inactive_org_returns_404(client):
    make_org("closed", "Closed College", active=False)
    url = reverse("organizations:detail", kwargs={"code": "closed"})
    response = client.get(url)
    assert response.status_code == 404
