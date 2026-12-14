# Demo members (seed)

Roadmap: 3.8

## What it does
`accounts.demo.seed_demo_members` (a `seed` step) creates 300 **fictional**,
verified members spread over every organization (27–28 each).

- Email: `demo.student<N>@<organization domain>` (Ontario Tech uses
  `ontariotechu.net`), password `carpool-demo`.
- Names: `Faker("en_CA")` with seed 2026, so every computer gets the same people.
- Home postal code: a real nearby FSA of the chosen campus (from
  `data/canadian_universities.yaml`) plus a random digit-letter-digit.
- `demo.student1` of each organization has role "both"; others are random.

## Design
- The password hash is computed once and reused, and users/profiles are created
  with `bulk_create`, so seeding stays fast.
- Idempotent: existing demo usernames are skipped.

## Tests
`accounts/tests/test_demo_seed.py`: count and idempotency, campus/organization
consistency, valid postal codes, documented login works.
