"""The Matches page: people at your campus who could share your commute."""

from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

from accounts.permissions import profile_required
from matching.services import ranked_matches


@profile_required
def match_list(request: HttpRequest) -> HttpResponse:
    member = request.member
    if not member.is_verified:
        return render(request, "matching/verify_first.html", status=403)
    return render(
        request, "matching/match_list.html", {"matches": ranked_matches(member), "member": member}
    )
