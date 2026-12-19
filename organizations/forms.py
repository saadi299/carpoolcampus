"""Forms for organization-related public actions."""

from django import forms

from organizations.models import OrganizationRequest, validate_domain

INPUT_CLASSES = (
    "w-full rounded-md border border-gray-300 px-3 py-2 text-sm "
    "focus:border-emerald-500 focus:outline-none focus:ring-1 "
    "focus:ring-emerald-500"
)


class OrganizationRequestForm(forms.ModelForm):
    """Public form allowing users to request that their organization be added."""

    class Meta:
        model = OrganizationRequest
        fields = ["organization_name", "email_domain", "contact_email", "message"]
        widgets = {
            "organization_name": forms.TextInput(
                attrs={
                    "class": INPUT_CLASSES,
                    "placeholder": "e.g. University of Guelph",
                }
            ),
            "email_domain": forms.TextInput(
                attrs={
                    "class": INPUT_CLASSES,
                    "placeholder": "e.g. uoguelph.ca",
                }
            ),
            "contact_email": forms.EmailInput(
                attrs={
                    "class": INPUT_CLASSES,
                    "placeholder": "e.g. student@uoguelph.ca",
                }
            ),
            "message": forms.Textarea(
                attrs={
                    "class": INPUT_CLASSES,
                    "rows": 4,
                    "placeholder": (
                        "Tell us more about your campus, student body, "
                        "or transport needs (optional)."
                    ),
                }
            ),
        }
        labels = {
            "organization_name": "Institution or Organization Name",
            "email_domain": "Primary Email Domain",
            "contact_email": "Your Contact Email",
            "message": "Additional Details (Optional)",
        }
        help_texts = {
            "email_domain": "The domain used in student/staff email addresses (e.g. utoronto.ca).",
            "contact_email": "We will email you once your institution has been reviewed.",
        }

    def clean_email_domain(self) -> str:
        """Validate and normalize the submitted domain."""
        domain = self.cleaned_data.get("email_domain", "").strip().lower()
        validate_domain(domain)
        return domain

    def clean_contact_email(self) -> str:
        """Normalize the contact email address."""
        email = self.cleaned_data.get("contact_email", "").strip().lower()
        return email
