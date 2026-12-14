"""Carpool requests: asking a match to share the ride."""

from django.contrib import messages
from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_POST

from accounts.permissions import profile_required
from carpools.models import CarpoolRequest
from carpools.services import (
    CannotAccept,
    accept_request,
    carpools_for,
    shared_weekdays,
    weekday_names,
)
from matching.services import candidates_for


@profile_required
@require_POST
def send_request(request: HttpRequest, profile_id: int) -> HttpResponse:
    """Ask a match to carpool. Only verified members can ask, and only their candidates."""
    member = request.member
    if not member.is_verified:
        raise Http404
    receiver = get_object_or_404(candidates_for(member), pk=profile_id)
    if CarpoolRequest.pending_between(member, receiver).exists():
        messages.info(request, f"You already have a pending request with {receiver.first_name}.")
        return redirect("matching:list")
    CarpoolRequest.objects.create(
        sender=member, receiver=receiver, message=request.POST.get("message", "").strip()[:300]
    )
    messages.success(request, f"Request sent to {receiver.first_name}.")
    return redirect("matching:list")


@profile_required
def inbox(request: HttpRequest) -> HttpResponse:
    """Requests the member received (default tab) or sent."""
    tab = "sent" if request.GET.get("tab") == "sent" else "received"
    member = request.member
    if tab == "sent":
        reqs = CarpoolRequest.objects.filter(sender=member).select_related("receiver__user")
    else:
        reqs = CarpoolRequest.objects.filter(receiver=member).select_related("sender__user")
    return render(request, "carpools/inbox.html", {"tab": tab, "carpool_requests": reqs})


# action -> (who may do it, new status, message)
ACTIONS = {
    "accept": ("receiver", CarpoolRequest.ACCEPTED, "You accepted {name}'s request."),
    "decline": ("receiver", CarpoolRequest.DECLINED, "You declined {name}'s request."),
    "cancel": ("sender", CarpoolRequest.CANCELLED, "You cancelled your request to {name}."),
}


@profile_required
@require_POST
def respond(request: HttpRequest, pk: int, action: str) -> HttpResponse:
    """Accept or decline (receiver) or cancel (sender) a pending request."""
    if action not in ACTIONS:
        raise Http404
    role, status, text = ACTIONS[action]
    carpool_request = get_object_or_404(
        CarpoolRequest.objects.select_related("sender__user", "receiver__user"),
        pk=pk,
        status=CarpoolRequest.PENDING,
        **{role: request.member},
    )
    if action == "accept":
        try:
            accept_request(carpool_request)
        except CannotAccept as exc:
            messages.error(request, str(exc))
            return redirect("carpools:inbox")
    else:
        apply_status(carpool_request, status)
    other = carpool_request.sender if role == "receiver" else carpool_request.receiver
    messages.success(request, text.format(name=other.first_name))
    return redirect(f"{reverse('carpools:inbox')}{'?tab=sent' if role == 'sender' else ''}")


def apply_status(carpool_request: CarpoolRequest, status: str) -> None:
    carpool_request.status = status
    carpool_request.responded_at = timezone.now()
    carpool_request.save(update_fields=["status", "responded_at"])


@profile_required
def my_carpools(request: HttpRequest) -> HttpResponse:
    """Carpools the member drives or rides in."""
    rows = [
        {
            "carpool": c,
            "is_driver": c.driver_id == request.member.pk,
            "riders": [m.profile for m in c.members.all()],
            "days": weekday_names(shared_weekdays(c)),
        }
        for c in carpools_for(request.member)
    ]
    return render(request, "carpools/my_carpools.html", {"rows": rows})
