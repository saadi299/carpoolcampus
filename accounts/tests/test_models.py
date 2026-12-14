import pytest
from django.core.exceptions import ValidationError

from accounts.tests.factories import make_member, make_org


@pytest.mark.django_db
def test_postal_area_is_first_three_characters():
    member = make_member(make_org(), postal="m1c1a4")
    assert member.home_postal_code == "M1C 1A4"
    assert member.postal_area == "M1C"


@pytest.mark.django_db
def test_campus_must_belong_to_same_organization():
    org = make_org("uoft")
    other = make_org("yorku")
    member = make_member(org)
    member.campus = other.campuses.first()
    with pytest.raises(ValidationError):
        member.full_clean()


@pytest.mark.django_db
def test_defaults_and_str():
    member = make_member(make_org("ubc"), username="sam")
    assert member.role == "rider"
    assert str(member) == "sam@ubc.ca (ubc)"
    assert member.first_name == "Sam"


@pytest.mark.django_db
def test_invalid_postal_code_rejected():
    member = make_member(make_org())
    member.home_postal_code = "D1A 1A1"
    with pytest.raises(ValidationError):
        member.full_clean()
