# Profile page

Roadmap: 3.5

## What it does
`/accounts/profile/` (`accounts:profile`, login required) shows the member's
name, email, organization, campus, role, postal area (first 3 characters only) and
email confirmation status. Sign-up now redirects here, and the header shows
"My profile" for members.

## Files
`accounts/views.py` (`profile`), `accounts/templates/accounts/profile.html`,
`accounts/urls.py`, `templates/base.html`.

## Notes
- Users without a member profile (for example the site admin) get a 404 here,
  and the header hides the link for them.

## Tests
`accounts/tests/test_profile.py`.
