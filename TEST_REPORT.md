# Test Report

## Automated regression tests

The Stage 6 suite passed all nine tests on the student's Mac (Python 3.14.5; screenshot showed 0.002 seconds). The final renamed Stage 7 suite was also run successfully in the development environment (9/9).

| Test | Expected behavior | Result |
|---|---|---|
| test_duplicate | Reject duplicate names | Pass |
| test_invalid_orders | Reject empty orders, missing items and invalid quantities | Pass |
| test_missing_order | Reject missing order numbers | Pass |
| test_persistence | Reload saved menu, orders and next order number | Pass |
| test_price_snapshot | Preserve original order prices | Pass |
| test_prices | Reject invalid prices | Pass |
| test_status | Enforce status transitions | Pass |
| test_total | Calculate order totals | Pass |
| test_unavailable | Reject unavailable drinks | Pass |

## Manual testing

The student marked all 15 Stage 6 checklist items complete: startup, automated suite, immediate invalid ID/quantity/availability checks, valid order creation, status update, price modification, drink creation, restart, saved orders/statuses, saved menu, sequential IDs, saved summary and exit. This is student-reported completion; not every manual result has an individual screenshot.

## Final verification

Run `python3 -m unittest -v test_coffee_shop` and launch `python3 coffee_shop.py` from the final repository on the student's Mac before submission. Final repository verification is pending.

## Known limitations

No authentication, concurrent clients, real payments or date-filtered sales reports. Local JSON storage is not a production database. Automated tests do not cover every possible input or storage failure.
