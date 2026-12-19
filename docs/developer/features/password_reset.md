# Password reset

Roadmap: 3.7

## What it does
- `/accounts/password-reset/` (`accounts:password_reset`): ask for a reset link by
  email. `EmailPasswordResetForm` lower-cases the email; Django matches it
  case-insensitively against active users with a usable password.
- The page always redirects to `/accounts/password-reset/sent/`
  (`accounts:password_reset_done`), whether or not the email has an account, so
  the form cannot be used to find out who is a member.
- The email (printed to the console in development) links to
  `/accounts/password-reset/<uidb64>/<token>/` (`accounts:password_reset_confirm`).
  The member chooses a new password with `StyledSetPasswordForm`, which runs the
  normal password validators, then lands on `/accounts/password-reset/complete/`
  (`accounts:password_reset_complete`).
- The login page links to the reset page ("Forgot your password?").

## Design
- Uses Django's built-in `PasswordResetView` family, so tokens come from
  `default_token_generator`: no table is needed, a link works once (it is tied to
  the password hash and last login) and expires after `PASSWORD_RESET_TIMEOUT`
  (Django default, 3 days).
- Templates live in `accounts/templates/accounts/` and are named explicitly on each
  view. The `registration/password_reset_*.html` names would be shadowed by the
  Django admin's own templates, because `django.contrib.admin` comes first in
  `INSTALLED_APPS`.
- `extra_email_context` sets `site_name` to `settings.SITE_NAME`, since the
  `sites` framework is not installed.
- No organization data is shown on these pages; only the member's own account is
  touched.

## Files
`accounts/forms.py`, `accounts/urls.py`,
`accounts/templates/accounts/password_reset_*.html`,
`accounts/templates/accounts/password_reset_email.txt`,
`accounts/templates/accounts/password_reset_subject.txt`,
`accounts/templates/registration/login.html`.

## Tests
`accounts/tests/test_password_reset.py`: login page link, email in any case,
unknown email sends nothing but looks the same, full reset flow, single-use link,
tampered link, weak or mismatched new password.

## Demo data
None needed. With `python manage.py seed`, reset any demo student's password and
copy the link from the `runserver` console.
