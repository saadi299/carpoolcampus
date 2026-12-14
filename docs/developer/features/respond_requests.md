# Accept, decline or cancel requests

Roadmap: 6.4

## What it does
POST `/carpools/requests/<id>/<action>/` (`carpools:respond`):

| Action | Who | New status |
|---|---|---|
| `accept` | receiver | accepted |
| `decline` | receiver | declined |
| `cancel` | sender | cancelled |

`responded_at` is set. The request is looked up with `status="pending"` and
`receiver=` or `sender=` the logged-in member, so the wrong side, other members,
unknown actions and already-answered requests all get 404. The inbox shows the
buttons for pending requests. `apply_status()` is reused when carpool groups are
created on accept (6.5).

## Tests
`carpools/tests/test_respond.py`.
