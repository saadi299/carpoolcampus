"""Helpers that keep every member inside their own organization.

Use these in every view that shows member data:

    @profile_required
    def my_view(request):
        qs = for_organization(Thing.objects.all(), request.member.organization)
"""

from collections.abc import Callable
from functools import wraps

from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import QuerySet
from django.http import Http404, HttpRequest, HttpResponse

from accounts.models import MemberProfile


def current_profile(request: HttpRequest) -> MemberProfile:
    """The logged-in member's profile, or 404 (e.g. for a staff account without one)."""
    profile = (
        MemberProfile.objects.select_related("user", "organization", "campus")
        .filter(user_id=request.user.pk)
        .first()
    )
    if profile is None:
        raise Http404("No member profile for this account.")
    return profile


def profile_required(view: Callable[..., HttpResponse]) -> Callable[..., HttpResponse]:
    """Require login and a member profile; the profile is available as request.member."""

    @login_required
    @wraps(view)
    def wrapper(request: HttpRequest, *args, **kwargs) -> HttpResponse:
        request.member = current_profile(request)
        return view(request, *args, **kwargs)

    return wrapper


class ProfileRequiredMixin(LoginRequiredMixin):
    """Class-based view version of profile_required."""

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            request.member = current_profile(request)
        return super().dispatch(request, *args, **kwargs)


def for_organization(queryset: QuerySet, organization, field: str = "organization") -> QuerySet:
    """Filter a queryset to one organization. `field` is the lookup path to it."""
    return queryset.filter(**{field: organization})
