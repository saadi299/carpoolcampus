import pytest
from django.http import Http404, HttpResponse
from django.test import RequestFactory
from django.views import View

from accounts.models import MemberProfile
from accounts.permissions import (
    ProfileRequiredMixin,
    current_profile,
    for_organization,
    profile_required,
)
from accounts.tests.factories import make_member, make_org


@pytest.fixture
def two_orgs():
    a, b = make_org("uoft"), make_org("yorku")
    return make_member(a, "ann"), make_member(b, "bob")


@pytest.mark.django_db
def test_current_profile_and_404(two_orgs, django_user_model):
    ann, _ = two_orgs
    request = RequestFactory().get("/")
    request.user = ann.user
    assert current_profile(request) == ann
    request.user = django_user_model.objects.create_user("staff", password="x-pass-123")
    with pytest.raises(Http404):
        current_profile(request)


@pytest.mark.django_db
def test_for_organization_never_leaks(two_orgs):
    ann, bob = two_orgs
    visible = for_organization(MemberProfile.objects.all(), ann.organization)
    assert list(visible) == [ann]
    assert bob not in visible


@pytest.mark.django_db
def test_decorator_sets_member(two_orgs):
    ann, _ = two_orgs
    seen = {}

    @profile_required
    def view(request):
        seen["member"] = request.member
        return HttpResponse("ok")

    request = RequestFactory().get("/")
    request.user = ann.user
    assert view(request).status_code == 200
    assert seen["member"] == ann


@pytest.mark.django_db
def test_mixin_sets_member(two_orgs):
    _, bob = two_orgs

    class Page(ProfileRequiredMixin, View):
        def get(self, request):
            return HttpResponse(request.member.organization.code)

    request = RequestFactory().get("/")
    request.user = bob.user
    assert Page.as_view()(request).content == b"yorku"


@pytest.mark.django_db
def test_profile_page_shows_only_own_data(client, two_orgs):
    ann, bob = two_orgs
    client.force_login(ann.user)
    html = client.get("/accounts/profile/").content.decode()
    assert "ann@uoft.ca" in html
    assert "bob@yorku.ca" not in html
