"""Who a member can be matched with, always inside their own organization."""

from django.db.models import QuerySet

from accounts.models import MemberProfile
from accounts.permissions import for_organization

COMPATIBLE_ROLES = {
    MemberProfile.ROLE_RIDER: [MemberProfile.ROLE_DRIVER, MemberProfile.ROLE_BOTH],
    MemberProfile.ROLE_DRIVER: [MemberProfile.ROLE_RIDER, MemberProfile.ROLE_BOTH],
    MemberProfile.ROLE_BOTH: [
        MemberProfile.ROLE_RIDER,
        MemberProfile.ROLE_DRIVER,
        MemberProfile.ROLE_BOTH,
    ],
}


def candidates_for(profile: MemberProfile) -> QuerySet[MemberProfile]:
    """Verified members of the same organization and campus with a compatible role."""
    if profile.campus_id is None:
        return MemberProfile.objects.none()
    qs = for_organization(MemberProfile.objects.all(), profile.organization)
    return (
        qs.filter(
            campus_id=profile.campus_id,
            is_verified=True,
            role__in=COMPATIBLE_ROLES[profile.role],
        )
        .exclude(pk=profile.pk)
        .select_related("user", "campus")
    )
