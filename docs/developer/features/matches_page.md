# My matches page

Roadmap: 5.7

## What it does
`/matches/` (`matching:list`, member login required) shows `ranked_matches()` for
the logged-in member: first name, role, postal area, distance rounded to the km,
shared weekdays and a score bar. **Matches** is in the header for members.

## Privacy rules
- Only verified members see matches; others get a 403 page asking them to confirm
  their email.
- Candidates always come from the member's own organization and campus.
- The page never shows an email address or a full postal code (tested).

## Files
`matching/views.py`, `matching/urls.py`, `matching/templates/matching/*.html`,
`config/urls.py`, `templates/base.html`.

## Tests
`matching/tests/test_views.py`, including a check that the seeded demo student
has matches.
