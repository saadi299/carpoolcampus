import pytest
from django.core.exceptions import ValidationError

from accounts.tests.factories import make_member, make_org
from carpools.models import CarpoolRequest


@pytest.fixture
def people():
    org = make_org("uoft")
    return make_member(org, "ann"), make_member(org, "ben"), make_member(make_org("yorku"), "cy")


@pytest.mark.django_db
def test_valid_request(people):
    ann, ben, _ = people
    req = CarpoolRequest(sender=ann, receiver=ben, message="Mondays?")
    req.full_clean()
    req.save()
    assert req.status == "pending"
    assert "ann@uoft.ca" in str(req)


@pytest.mark.django_db
def test_not_to_self(people):
    ann, _, _ = people
    with pytest.raises(ValidationError):
        CarpoolRequest(sender=ann, receiver=ann).full_clean()


@pytest.mark.django_db
def test_same_organization_only(people):
    ann, _, cy = people
    with pytest.raises(ValidationError):
        CarpoolRequest(sender=ann, receiver=cy).full_clean()


@pytest.mark.django_db
def test_one_pending_per_pair_in_either_direction(people):
    ann, ben, _ = people
    CarpoolRequest.objects.create(sender=ann, receiver=ben)
    with pytest.raises(ValidationError):
        CarpoolRequest(sender=ann, receiver=ben).full_clean()
    with pytest.raises(ValidationError):
        CarpoolRequest(sender=ben, receiver=ann).full_clean()


@pytest.mark.django_db
def test_new_request_allowed_after_decline(people):
    ann, ben, _ = people
    CarpoolRequest.objects.create(sender=ann, receiver=ben, status="declined")
    CarpoolRequest(sender=ann, receiver=ben).full_clean()


@pytest.mark.django_db
def test_message_max_length(people):
    ann, ben, _ = people
    with pytest.raises(ValidationError):
        CarpoolRequest(sender=ann, receiver=ben, message="x" * 301).full_clean()
