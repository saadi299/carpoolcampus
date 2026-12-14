# Carpool groups

Roadmap: 6.5

## Models
| Model | Fields |
|---|---|
| `Carpool` | `campus`, `driver` (member), `created_at` |
| `CarpoolMember` | `carpool`, `profile` (a rider), `joined_at`; unique per carpool and profile |

## Accepting a request (`carpools.services.accept_request`)
1. `choose_driver`: the **receiver** drives if their role is driver or both;
   otherwise the **sender** if they can; otherwise `CannotAccept` ("Neither of you
   can drive…") and the request stays pending.
2. The rider is added to the driver's carpool for the driver's campus, created on
   first accept (`get_or_create`), so later riders join the same carpool.
3. The request becomes accepted. Everything runs in one transaction.

Admin: **Carpools → Carpools** with riders inline.

## Tests
`carpools/tests/test_groups.py`.
