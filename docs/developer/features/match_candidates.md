# Match candidates

Roadmap: 5.5

## What it does
`matching.services.candidates_for(profile)` returns the members someone could be
matched with:

- same **organization** (via `for_organization`) and same **campus**;
- **verified** email;
- not the member themselves;
- compatible **role**: a rider needs a driver or "both", a driver needs a rider or
  "both", and "both" matches anyone.

Members without a campus have no candidates.

## Tests
`matching/tests/test_candidates.py`: organization isolation, unverified/self/other
campus excluded, the full role table, no campus.
