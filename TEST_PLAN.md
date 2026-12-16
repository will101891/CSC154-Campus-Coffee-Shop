# Formal Test Plan — CSC-154

William Donelson | Campus Coffee Shop Ordering System

## Environment and setup

Each case starts with a fresh copy of coffee_shop.py in an isolated temporary directory, with no saved JSON file. Run with Python 3.10 or newer. Results below are from actual scripted console runs in the development environment; they do not claim a new macOS run.

## TC-01 — Valid customer order

**Action:** From main menu choose Customer (1), Place order (2), Coffee ID 1 quantity 2, Latte ID 2 quantity 1, then 0 to submit. Return and exit.

**Expected result:** Order #1001 received! Status: New; Total: $9.25 / 1 saved order(s); normal exit.

**Actual result:** Order #1001 received! Status: New; Total: $9.25 / 1 saved order(s); exit code 0.

**Status:** PASS

## TC-02 — Non-numeric drink ID

**Action:** Choose Customer (1), Place order (2), enter abc at Drink ID, then 0 to submit the empty order. Return and exit.

**Expected result:** Error: Please enter a whole number. / Error: Choose at least one drink before submitting. / 0 saved order(s); normal exit.

**Actual result:** Error: Please enter a whole number. / Error: Choose at least one drink before submitting. / 0 saved order(s); exit code 0.

**Status:** PASS

## TC-03 — Negative quantity

**Action:** Choose Customer (1), Place order (2), Coffee ID 1, quantity -2, then 0 to submit. Return and exit.

**Expected result:** Error: Quantity must be a positive whole number. / Error: Choose at least one drink before submitting. / 0 saved order(s); normal exit.

**Actual result:** Error: Quantity must be a positive whole number. / Error: Choose at least one drink before submitting. / 0 saved order(s); exit code 0.

**Status:** PASS

## TC-04 — Unavailable drink

**Action:** Choose Manager (3), Change availability (4), Latte ID 2. Return, choose Customer (1), Place order (2), enter ID 2, then 0. Return and exit.

**Expected result:** Latte: Sold out / Error: Latte is unavailable. / Error: Choose at least one drink before submitting. / 0 saved order(s); normal exit.

**Actual result:** Latte: Sold out / Error: Latte is unavailable. / Error: Choose at least one drink before submitting. / 0 saved order(s); exit code 0.

**Status:** PASS

## TC-05 — Order status transitions

**Action:** Create one coffee order as Customer. Return, choose Barista (2), Update status (2), order 1001; repeat twice. Return to Customer, Check status (3), order 1001. Return and exit.

**Expected result:** Order #1001: Preparing / Order #1001: Ready / Error: Order is already ready for pickup. / 1 saved order(s); normal exit.

**Actual result:** Order #1001: Preparing / Order #1001: Ready / Error: Order is already ready for pickup. / 1 saved order(s); exit code 0.

**Status:** PASS
