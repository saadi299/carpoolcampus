# Send a carpool request

Roadmap: 6.2

## What it does
Each match on `/matches/` has an **Ask to carpool** form (optional message, max
300 characters) that POSTs to `/carpools/request/<profile_id>/`
(`carpools:send_request`).

## Rules
- POST only; member login required; the sender must be verified.
- The receiver is looked up inside `candidates_for(sender)`, so only real matches
  can be asked (other organizations, same-role riders and yourself get 404).
- If a pending request already exists between the two (either direction), no new
  one is created and a friendly message is shown.

Match detail pages (roadmap 5.9) will reuse this endpoint.

## Tests
`carpools/tests/test_send.py`.
