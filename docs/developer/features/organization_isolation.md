# Organization isolation helpers

Roadmap: 3.9

Members must never see another organization's data. `accounts/permissions.py`
gives every view the same tools:

| Helper | Use |
|---|---|
| `current_profile(request)` | the logged-in member's profile, or 404 |
| `@profile_required` | login + profile; sets `request.member` |
| `ProfileRequiredMixin` | the same for class-based views |
| `for_organization(qs, org, field="organization")` | filter any queryset to one organization (use `field` for paths like `"profile__organization"`) |

The profile pages now use `@profile_required`.

## Rule for new features
Every list or detail view of member data starts from
`for_organization(..., request.member.organization)` and has a test proving
another organization's data is not shown.

## Tests
`accounts/tests/test_permissions.py`.
