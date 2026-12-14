"""Carpool requests: asking a match to share the ride."""

from django.contrib import messages
from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect
from django.views.decorators.http import require_POST

from accounts.permissions import profile_required
from carpools.models import CarpoolRequest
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
