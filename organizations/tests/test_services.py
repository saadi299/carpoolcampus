import pytest

from organizations.models import EmailDomain, Organization
from organizations.services import organization_for_email


@pytest.mark.django_db
class TestOrganizationForEmail:
    def test_exact_match(self):
        org = Organization.objects.create(
            code="utoronto", name="University of Toronto", province="ON"
        )
        EmailDomain.objects.create(organization=org, domain="utoronto.ca")

        result = organization_for_email("student@utoronto.ca")
        assert result == org

    def test_uppercase_input(self):
        org = Organization.objects.create(
            code="uwaterloo", name="University of Waterloo", province="ON"
        )
        EmailDomain.objects.create(organization=org, domain="uwaterloo.ca")

        result = organization_for_email("STUDENT@UWATERLOO.CA")
        assert result == org

    def test_whitespace_handling(self):
        org = Organization.objects.create(
            code="ubc", name="University of British Columbia", province="BC"
        )
        EmailDomain.objects.create(organization=org, domain="ubc.ca")

        result = organization_for_email("  student@ubc.ca  ")
        assert result == org

    def test_unknown_domain(self):
        org = Organization.objects.create(code="mcgill", name="McGill University", province="QC")
        EmailDomain.objects.create(organization=org, domain="mcgill.ca")

        result = organization_for_email("student@unknown.ca")
        assert result is None

    def test_inactive_organization(self):
        org = Organization.objects.create(
            code="inactive-u", name="Inactive University", province="ON", is_active=False
        )
        EmailDomain.objects.create(organization=org, domain="inactive.ca")

        result = organization_for_email("student@inactive.ca")
        assert result is None

    def test_lookalike_domain(self):
        org = Organization.objects.create(
            code="utoronto", name="University of Toronto", province="ON"
        )
        EmailDomain.objects.create(organization=org, domain="utoronto.ca")

        result = organization_for_email("hacker@evil-utoronto.ca")
        assert result is None

    def test_subdomain_exact_matching(self):
        org = Organization.objects.create(
            code="utoronto", name="University of Toronto", province="ON"
        )
        EmailDomain.objects.create(organization=org, domain="mail.utoronto.ca")

        # Specific subdomain match
        assert organization_for_email("student@mail.utoronto.ca") == org
        # Base domain should not match if only the subdomain is registered
        assert organization_for_email("student@utoronto.ca") is None

    def test_multiple_domains_for_same_organization(self):
        org = Organization.objects.create(
            code="uottawa", name="University of Ottawa", province="ON"
        )
        EmailDomain.objects.create(organization=org, domain="uottawa.ca")
        EmailDomain.objects.create(organization=org, domain="alumni.uottawa.ca")

        assert organization_for_email("staff@uottawa.ca") == org
        assert organization_for_email("grad@alumni.uottawa.ca") == org

    def test_domain_with_mixed_casing_in_database(self):
        org = Organization.objects.create(code="dal", name="Dalhousie University", province="NS")
        EmailDomain.objects.create(organization=org, domain="dal.ca")

        assert organization_for_email("student@DAL.CA") == org
        assert organization_for_email("student@Dal.Ca") == org

    def test_invalid_emails(self):
        assert organization_for_email("") is None
        assert organization_for_email("   ") is None
        assert organization_for_email("invalid-email") is None
        assert organization_for_email("too@many@ats.com") is None
        assert organization_for_email("user@") is None
        assert organization_for_email("@utoronto.ca") is None
        assert organization_for_email("@") is None
        assert organization_for_email(None) is None
