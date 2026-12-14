import pytest
from django.contrib.auth import authenticate
from django.core.management import call_command

from accounts.demo import DEMO_PASSWORD, TOTAL_MEMBERS
from accounts.models import MemberProfile
from core.validators import validate_canadian_postal_code


@pytest.mark.django_db
def test_seed_creates_demo_members_once(settings):
    settings.DEBUG = True
    call_command("seed")
    call_command("seed")
    demo = MemberProfile.objects.filter(user__username__startswith="demo.student")
    assert demo.count() == TOTAL_MEMBERS
    assert demo.filter(is_verified=True).count() == TOTAL_MEMBERS
    assert demo.values("organization").distinct().count() == 11


@pytest.mark.django_db
def test_demo_members_are_consistent(settings):
    settings.DEBUG = True
    call_command("seed")
    for member in MemberProfile.objects.select_related("campus", "user"):
        assert member.campus.organization_id == member.organization_id
        validate_canadian_postal_code(member.home_postal_code)
        domain = member.user.email.split("@")[1]
        assert member.organization.email_domains.filter(domain=domain).exists()


@pytest.mark.django_db
def test_documented_demo_login_works(settings):
    settings.DEBUG = True
    call_command("seed")
    user = authenticate(username="demo.student1@ontariotechu.net", password=DEMO_PASSWORD)
    assert user is not None
    assert user.profile.organization.code == "ontariotech"
    assert user.profile.role == "both"
