# User Manual

Start with `python3 coffee_shop.py`. Choose 1 for Customer, 2 for Barista, 3 for Manager, or 4 to exit. In each role, 0 returns to the main menu.

## Customer
1. Choose 1 to view available drinks.
2. Choose 2 to place an order. Enter a drink ID and positive whole-number quantity. Repeat as needed, then enter 0 at the drink ID prompt to submit. Record the order number.
3. Choose 3 and enter the order number to check its status.

Invalid or unavailable drink IDs and invalid quantities are rejected before adding that selection. At least one valid selection is required.

## Barista
1. Choose 1 to view orders and totals.
2. Choose 2 and enter an order number to advance New to Preparing, or Preparing to Ready. Ready orders cannot advance further.

## Manager
1. View menu (including sold-out drinks).
2. Add a drink using a unique name and valid price.
3. Update price using the drink ID and new price.
4. Toggle availability using the drink ID.
5. View saved order counts, drink quantities and simulated order values.

Prices must be $0.01–$9999.99 with at most two decimal places. Existing orders retain their original prices.

## Data and troubleshooting

Successful changes are saved locally in `coffee_shop_data.json`. Exit with main menu option 4 and restart to retrieve saved records. To reset for a demonstration, close the app and move the JSON file to a backup location before restarting. Do not delete data you need. If a file is not found, check your current folder and filename with `pwd` and `ls` on macOS.
