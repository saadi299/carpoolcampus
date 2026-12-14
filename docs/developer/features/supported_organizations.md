# Supported organizations page

Roadmap: 2.5

## What it does
Public page at `/organizations/` (`organizations:list`) listing every active
organization as a card: name, province, number of campuses and the email
domains people sign up with. "Organizations" is linked in the header.

## Files
| File | Role |
|---|---|
| `organizations/views.py` | `active_organizations()` queryset and `organization_list` view |
| `organizations/urls.py` | routes, namespace `organizations` |
| `organizations/templates/organizations/organization_list.html` | cards |
| `config/urls.py` | mounts the app at `/organizations/` |
| `templates/base.html` | header link |

## Design decisions
- Inactive organizations are hidden.
- Campus count comes from `annotate(Count)` and domains from `prefetch_related`,
  so the page uses a constant number of queries however many organizations exist.

## Tests
`organizations/tests/test_views.py`: listing, inactive hidden, bounded query
count, header link.
