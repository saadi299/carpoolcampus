# Member profile model

Roadmap: 3.1

## What it does
`accounts.MemberProfile` links a Django login (`User`) to exactly one
`Organization`, an optional `Campus`, a role (rider / driver / both) and a home
postal code. `postal_area` returns only the first three characters, the only part
of the postal code ever shown to other members.

## Files
| File | Role |
|---|---|
| `accounts/models.py` | `MemberProfile` |
| `accounts/admin.py` | admin list with organization, role and verified filters |
| `accounts/tests/factories.py` | `make_org` / `make_member` test helpers shared by all apps |
| `conftest.py` | fast password hasher for the test suite |

## Rules
- `organization` uses `PROTECT`: an organization with members cannot be deleted by accident.
- `clean()` rejects a campus from another organization.
- Postal codes are validated with `core.validators` and stored as `A1A 1A1`.
