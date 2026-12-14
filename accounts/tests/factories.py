"""Small helpers for building test data across apps."""

from decimal import Decimal

from django.contrib.auth import get_user_model

from accounts.models import MemberProfile
from organizations.models import Campus, EmailDomain, Organization


def make_org(code="uoft", name=None, campuses=1, lat="43.660000", lng="-79.390000"):
    org = Organization.objects.create(code=code, name=name or code.upper(), province="ON")
    EmailDomain.objects.create(organization=org, domain=f"{code}.ca")
    for i in range(campuses):
        Campus.objects.create(
            organization=org,
            name=f"Campus {i}",
            address="1 Main St",
            postal_code="M5S 1A1",
            lat=Decimal(lat),
            lng=Decimal(lng),
        )
    return org


def make_member(org, username="alex", role="rider", verified=True, postal="M1C 1A4", **extra):
    user = get_user_model().objects.create_user(
        username=f"{username}@{org.code}.ca",
        email=f"{username}@{org.code}.ca",
        password="pass-12345-word",  # noqa: S106
        first_name=username.title(),
    )
    return MemberProfile.objects.create(
        user=user,
        organization=org,
        campus=org.campuses.first(),
        role=role,
        is_verified=verified,
        home_postal_code=postal,
        **extra,
    )
