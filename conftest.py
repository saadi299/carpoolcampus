"""Shared test settings: a fast password hasher keeps the suite quick."""

import pytest


@pytest.fixture(autouse=True)
def _fast_password_hasher(settings):
    settings.PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]


@pytest.fixture(autouse=True)
def _no_network_geocoding(settings):
    """Tests never call the real geocoding service; geo tests mock it explicitly."""
    settings.GEOCODING_ENABLED = False
