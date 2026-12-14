"""Public pages about the organizations that use CarpoolCampus."""

from django.db.models import Count, Prefetch
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

from organizations.models import EmailDomain, Organization


def active_organizations():
    """Active organizations with their domains and campus count, in two queries."""
    return (
        Organization.objects.filter(is_active=True)
        .annotate(campus_count=Count("campuses", distinct=True))
        .prefetch_related(
            Prefetch("email_domains", queryset=EmailDomain.objects.order_by("domain"))
        )
        .order_by("name")
    )


def organization_list(request: HttpRequest) -> HttpResponse:
    """List every active organization members can join."""
    return render(
        request,
        "organizations/organization_list.html",
        {"organizations": active_organizations()},
    )
