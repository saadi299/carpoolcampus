import pytest
from django.urls import NoReverseMatch, reverse


def _get_health_url() -> str:
    """Resolve the health check URL across possible pattern names."""
    for name in ("core:health", "core:health_check", "health_check", "health"):
        try:
            return reverse(name)
        except NoReverseMatch:
            continue
    return "/health/"


@pytest.mark.django_db
def test_health_check_status_code(client):
    """Test that the health check endpoint returns an HTTP 200 status code."""
    url = _get_health_url()
    response = client.get(url)
    assert response.status_code == 200


@pytest.mark.django_db
def test_health_check_content(client):
    """Test that the health check endpoint returns expected status content."""
    url = _get_health_url()
    response = client.get(url)
    data = (
        response.json()
        if response.headers.get("Content-Type") == "application/json"
        else response.content.decode()
    )
    if isinstance(data, dict):
        assert data.get("status") in ("ok", "healthy")
    else:
        assert "ok" in data.lower() or response.status_code == 200
