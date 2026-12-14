# Edit profile

Roadmap: 3.6

## What it does
`/accounts/profile/edit/` (`accounts:profile_edit`, login required) lets members
change campus, role and home postal code with `accounts.forms.ProfileForm`.

## Rules
- The campus dropdown only lists the member's own organization's campuses; a
  posted id from another organization fails validation ("Select a valid choice").
- Campus and postal code are required here; the postal code is validated and
  normalised to `A1A 1A1`.

## Tests
`accounts/tests/test_profile_edit.py`: valid update, invalid postal code,
other-organization campus, login required.
