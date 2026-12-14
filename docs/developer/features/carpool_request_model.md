# Carpool request model

Roadmap: 6.1

## What it does
`carpools.CarpoolRequest`: `sender` and `receiver` (member profiles), `status`
(pending / accepted / declined / cancelled), optional `message` (max 300
characters), `created_at`, `responded_at`.

## Rules (`clean()`)
- Not to yourself.
- Both members must be in the same organization.
- At most one **pending** request per pair, in either direction
  (`CarpoolRequest.pending_between(a, b)`). After a decline or cancel, a new
  request is allowed.

Admin: **Carpools → Carpool requests**, filterable by status and organization.

## Tests
`carpools/tests/test_models.py`.
