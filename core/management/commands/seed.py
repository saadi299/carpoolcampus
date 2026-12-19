"""
Load demo data for local development.

Run:  python manage.py seed

The command is safe to run many times; it only creates what is missing.
It refuses to run when DEBUG is off, so demo accounts never reach production.

Every feature that needs demo data adds a step to SEED_STEPS below.
"""

from decimal import Decimal
from pathlib import Path

import yaml
from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError

from accounts.demo import seed_demo_members
from matching.demo import seed_demo_home_locations
from organizations.models import Campus, EmailDomain, Organization, OrganizationRequest
from timetables.demo import seed_demo_timetables

DEMO_ADMIN_USERNAME = "admin"
DEMO_ADMIN_PASSWORD = "carpool-admin-demo"  # noqa: S105 - development-only demo account


def seed_admin(stdout) -> None:
    user_model = get_user_model()
    if user_model.objects.filter(username=DEMO_ADMIN_USERNAME).exists():
        stdout.write("  admin user already exists")
        return
    user_model.objects.create_superuser(
        username=DEMO_ADMIN_USERNAME,
        email="admin@example.com",
        password=DEMO_ADMIN_PASSWORD,
    )
    stdout.write(f"  created admin user ({DEMO_ADMIN_USERNAME} / {DEMO_ADMIN_PASSWORD})")


def seed_canadian_universities(stdout) -> None:
    """Load canadian_universities.yaml and create or update organizations, domains, campuses."""
    yaml_path = Path(settings.BASE_DIR) / "data" / "canadian_universities.yaml"
    if not yaml_path.exists():
        stdout.write(f"  file not found: {yaml_path}")
        return

    with open(yaml_path, encoding="utf-8") as f:
        data = yaml.safe_load(f)

    for org_data in data.get("organizations", []):
        code = org_data["code"]
        name = org_data["name"]
        province = org_data["province"]

        org, created = Organization.objects.update_or_create(
            code=code,
            defaults={
                "name": name,
                "province": province,
                "is_active": True,
            },
        )
        status = "created" if created else "updated"
        stdout.write(f"  organization {org.code} ({status})")

        domains_list = org_data.get("domains") or org_data.get("email_domains") or []
        for domain_item in domains_list:
            if isinstance(domain_item, dict):
                domain_str = domain_item.get("domain", "")
            else:
                domain_str = str(domain_item)

            domain_clean = domain_str.strip().lower()
            if not domain_clean:
                continue

            email_domain, d_created = EmailDomain.objects.update_or_create(
                domain=domain_clean,
                defaults={"organization": org},
            )
            d_status = "created" if d_created else "updated"
            stdout.write(f"    domain {email_domain.domain} ({d_status})")

        for campus_data in org_data.get("campuses", []):
            lat = (
                Decimal(str(campus_data["lat"]))
                if campus_data.get("lat") is not None
                else Decimal("0")
            )
            lng = (
                Decimal(str(campus_data["lng"]))
                if campus_data.get("lng") is not None
                else Decimal("0")
            )

            campus, c_created = Campus.objects.update_or_create(
                organization=org,
                name=campus_data["name"],
                defaults={
                    "address": campus_data.get("address", ""),
                    "postal_code": campus_data.get("postal_code", ""),
                    "lat": lat,
                    "lng": lng,
                },
            )
            c_status = "created" if c_created else "updated"
            stdout.write(f"    campus {campus.name} ({c_status})")


def seed_organization_requests(stdout) -> None:
    """Create sample organization requests for testing moderation in the Django admin."""
    sample_requests = [
        {
            "organization_name": "Trent University",
            "email_domain": "trentu.ca",
            "contact_email": "student-life@trentu.ca",
            "message": "We have students commuting daily between Peterborough and Oshawa campuses.",
            "status": OrganizationRequest.STATUS_NEW,
        },
        {
            "organization_name": "Brock University",
            "email_domain": "brocku.ca",
            "contact_email": "transit@brocku.ca",
            "message": "Students in Niagara region looking for ride-sharing options.",
            "status": OrganizationRequest.STATUS_APPROVED,
        },
        {
            "organization_name": "Example Spam Institution",
            "email_domain": "spamexample.com",
            "contact_email": "bot@spamexample.com",
            "message": "Automated solicitation message.",
            "status": OrganizationRequest.STATUS_REJECTED,
        },
    ]

    for req_data in sample_requests:
        req, created = OrganizationRequest.objects.get_or_create(
            email_domain=req_data["email_domain"],
            defaults=req_data,
        )
        status_label = "created" if created else "already exists"
        stdout.write(f"  organization request {req.organization_name} ({status_label})")


# Ordered list of (label, function). Later features append their own steps.
SEED_STEPS = [
    ("Demo admin account", seed_admin),
    ("Canadian universities, domains, and campuses", seed_canadian_universities),
    ("Demo organization requests", seed_organization_requests),
    ("Fictional demo members", seed_demo_members),
    ("Demo timetables", seed_demo_timetables),
    ("Demo home locations", seed_demo_home_locations),
]


class Command(BaseCommand):
    help = "Create demo data for local development (never runs with DEBUG off)."

    def handle(self, *args, **options):
        if not settings.DEBUG:
            raise CommandError("Refusing to seed demo data while DEBUG is off.")
        for label, step in SEED_STEPS:
            self.stdout.write(self.style.MIGRATE_HEADING(label))
            step(self.stdout)
        self.stdout.write(self.style.SUCCESS("Seed complete."))
