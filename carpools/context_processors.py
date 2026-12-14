"""Header badge: how many carpool requests are waiting for the member's answer."""

from carpools.models import CarpoolRequest


def pending_requests(request) -> dict:
    user = getattr(request, "user", None)
    if not (user and user.is_authenticated):
        return {}
    count = CarpoolRequest.objects.filter(
        receiver__user_id=user.pk, status=CarpoolRequest.PENDING
    ).count()
    return {"pending_request_count": count}
