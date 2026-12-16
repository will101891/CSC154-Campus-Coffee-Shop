# Campus Coffee Shop Ordering System

**CSC-154 | William Donelson**

A Python command-line prototype that replaces paper cup orders with a digital ordering workflow. The project demonstrates planning, implementation, testing and version control across the SDLC.

## Run the application

Install Python 3.10 or newer. No third-party packages are required. Open a terminal in the repository folder and run:

```sh
python3 coffee_shop.py
```

On Windows, use `py` instead of `python3` if needed.

## Features

- Customer: view available drinks, submit orders and check status.
- Barista: view orders and advance status from New to Preparing to Ready.
- Manager: add drinks, change prices and availability, and view saved order totals.
- Local JSON persistence and input validation.

## Testing

```sh
python3 -m unittest -v test_coffee_shop
```

See [USER_MANUAL.md](USER_MANUAL.md), [TEST_REPORT.md](TEST_REPORT.md) and [CHANGELOG.md](CHANGELOG.md). The planning portfolio is maintained separately in this repository.

## Scope and limitations

This is a local, single-process prototype. Role selection is not authentication. No real payments, native mobile app or full retail platform are implemented. Sales totals are simulated values across all saved orders, not daily accounting totals. Local data is stored in `coffee_shop_data.json` beside the script; do not commit it. Concurrent use is unsupported. A malformed data file or failed save may stop the program; back up local data before editing or resetting it.
