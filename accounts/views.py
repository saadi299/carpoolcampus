"""Sign-up and account pages."""

from django.contrib import messages
from django.contrib.auth import get_user_model, login
from django.db import transaction
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render

from accounts.forms import SignUpForm
from accounts.models import MemberProfile


def signup(request: HttpRequest) -> HttpResponse:
    """Create a login and a member profile in the organization of the email domain."""
    if request.user.is_authenticated:
        return redirect("core:home")
    form = SignUpForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        email = form.cleaned_data["email"]
        with transaction.atomic():
            user = get_user_model().objects.create_user(
                username=email,
                email=email,
                password=form.cleaned_data["password1"],
                first_name=form.cleaned_data["first_name"].strip(),
            )
            MemberProfile.objects.create(
                user=user,
                organization=form.organization,
                campus=form.organization.campuses.order_by("name").first(),
            )
        login(request, user, backend="django.contrib.auth.backends.ModelBackend")
        messages.success(request, f"Welcome! You joined {form.organization.name}.")
        return redirect("core:home")
    return render(request, "accounts/signup.html", {"form": form})
