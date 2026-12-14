# My carpools page

Roadmap: 6.6

## What it does
`/carpools/` (`carpools:list`) lists the carpools the member drives or rides in:
campus, "You drive" / "You ride", driver and riders (first names only) and the
**days everyone shares**. **Carpools** is in the header for members.

## Services (`carpools/services.py`)
| Function | Returns |
|---|---|
| `carpools_for(member)` | carpools where the member is driver or rider, with people and classes prefetched |
| `shared_weekdays(carpool)` | weekdays where **every** rider shares the driver's commute (intersection of `shared_days_from`) |

## Privacy
Only carpools the member belongs to are listed (tested).

## Tests
`carpools/tests/test_my_carpools.py`.
