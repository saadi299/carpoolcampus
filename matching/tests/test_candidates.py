import pytest

from accounts.tests.factories import make_member, make_org
from matching.services import candidates_for


@pytest.fixture
def org():
    return make_org("uoft", campuses=2)


@pytest.mark.django_db
def test_other_organization_never_included(org):
    me = make_member(org, "me", role="both")
    make_member(org, "mate", role="driver")
    make_member(make_org("yorku"), "stranger", role="driver")
    names = {c.user.first_name for c in candidates_for(me)}
    assert names == {"Mate"}


@pytest.mark.django_db
def test_unverified_self_and_other_campus_excluded(org):
    me = make_member(org, "me", role="both")
    make_member(org, "unverified", role="driver", verified=False)
    far = make_member(org, "far", role="driver")
    far.campus = org.campuses.order_by("name").last()
    far.save()
    assert list(candidates_for(me)) == []


@pytest.mark.django_db
@pytest.mark.parametrize(
    "my_role,their_role,expected",
    [
        ("rider", "rider", False),
        ("rider", "driver", True),
        ("rider", "both", True),
        ("driver", "driver", False),
        ("driver", "rider", True),
        ("both", "rider", True),
        ("both", "both", True),
    ],
)
def test_role_rules(org, my_role, their_role, expected):
    me = make_member(org, "me", role=my_role)
    them = make_member(org, "them", role=their_role)
    assert (them in candidates_for(me)) is expected


@pytest.mark.django_db
def test_no_campus_no_candidates(org):
    me = make_member(org, "me")
    me.campus = None
    me.save()
    make_member(org, "driver", role="driver")
    assert list(candidates_for(me)) == []
