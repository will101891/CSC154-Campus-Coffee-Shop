"""Campus Coffee Shop Ordering System — CSC-154 Stage 5: Manager menu management and reporting.

The application stores menu changes and orders in memory for the current session.
No accounts, real payments, or external services are used.
"""

from dataclasses import dataclass
from decimal import Decimal, InvalidOperation


@dataclass
class MenuItem:
    item_id: int
    name: str
    price: Decimal
    available: bool = True


@dataclass
class Order:
    order_id: int
    items: list[tuple[str, int, Decimal]]  # name, quantity, unit price
    status: str = "New"

    @property
    def total(self) -> Decimal:
        return sum((price * qty for _, qty, price in self.items), Decimal("0.00"))


class CoffeeShop:
    def __init__(self):
        self.menu = {
            1: MenuItem(1, "Coffee", Decimal("2.50")),
            2: MenuItem(2, "Latte", Decimal("4.25")),
            3: MenuItem(3, "Cappuccino", Decimal("4.00")),
            4: MenuItem(4, "Hot Chocolate", Decimal("3.25")),
        }
        self.orders = {}
        self.next_order_id = 1001

    def place_order(self, selections: list[tuple[int, int]]) -> Order:
        if not selections:
            raise ValueError("Choose at least one drink before submitting.")
        quantities = {}
        for item_id, quantity in selections:
            if item_id not in self.menu:
                raise ValueError(f"Menu item {item_id} does not exist.")
            if not self.menu[item_id].available:
                raise ValueError(f"{self.menu[item_id].name} is unavailable.")
            if type(quantity) is not int or quantity <= 0:
                raise ValueError("Quantity must be a positive whole number.")
            quantities[item_id] = quantities.get(item_id, 0) + quantity
        items = [
            (self.menu[item_id].name, qty, self.menu[item_id].price)
            for item_id, qty in quantities.items()
        ]
        order = Order(self.next_order_id, items)
        self.orders[order.order_id] = order
        self.next_order_id += 1
        return order

    def get_order(self, order_id: int) -> Order:
        if order_id not in self.orders:
            raise ValueError("Order number not found.")
        return self.orders[order_id]

    def advance_order(self, order_id: int) -> Order:
        order = self.get_order(order_id)
        if order.status == "Ready":
            raise ValueError("Order is already ready for pickup.")
        order.status = {"New": "Preparing", "Preparing": "Ready"}[order.status]
        return order


    def get_item(self, item_id: int) -> MenuItem:
        if item_id not in self.menu:
            raise ValueError("Menu item not found.")
        return self.menu[item_id]

    def add_item(self, name: str, price: Decimal) -> MenuItem:
        name = name.strip()
        if not name:
            raise ValueError("Drink name cannot be empty.")
        if any(item.name.casefold() == name.casefold() for item in self.menu.values()):
            raise ValueError("A drink with that name already exists.")
        item_id = max(self.menu, default=0) + 1
        item = MenuItem(item_id, name, validate_price(price))
        self.menu[item_id] = item
        return item

    def update_price(self, item_id: int, price: Decimal):
        self.get_item(item_id).price = validate_price(price)

    def toggle_availability(self, item_id: int) -> MenuItem:
        item = self.get_item(item_id)
        item.available = not item.available
        return item

    def show_summary(self):
        print("\n--- Session Sales and Order Summary ---")
        print(f"Total orders: {len(self.orders)}")
        for status in ("New", "Preparing", "Ready"):
            print(f"{status}: {sum(o.status == status for o in self.orders.values())}")
        total = sum((o.total for o in self.orders.values()), Decimal("0.00"))
        ready = sum((o.total for o in self.orders.values() if o.status == "Ready"), Decimal("0.00"))
        drinks = sum(qty for o in self.orders.values() for _, qty, _ in o.items)
        print(f"Drinks ordered: {drinks}")
        print(f"Total order value: ${total:.2f}")
        print(f"Ready order value: ${ready:.2f}")
        print("No real payments are processed.")


def validate_price(price: Decimal) -> Decimal:
    if not price.is_finite() or price <= 0 or price > Decimal("9999.99"):
        raise ValueError("Price must be between $0.01 and $9999.99.")
    if price != price.quantize(Decimal("0.01")):
        raise ValueError("Price must have no more than two decimal places.")
    return price.quantize(Decimal("0.01"))


def ask_price(prompt: str) -> Decimal:
    try:
        return validate_price(Decimal(input(prompt).strip()))
    except InvalidOperation as exc:
        raise ValueError("Please enter a valid price.") from exc


def ask_int(prompt: str) -> int:
    try:
        return int(input(prompt).strip())
    except ValueError as exc:
        raise ValueError("Please enter a whole number.") from exc


def show_menu(shop: CoffeeShop, include_unavailable: bool = False):
    print("\n--- Coffee Shop Menu ---")
    for item in shop.menu.values():
        if include_unavailable or item.available:
            label = "Available" if item.available else "Sold out"
            print(f"{item.item_id}. {item.name:<18} ${item.price:.2f}  [{label}]")


def customer_menu(shop: CoffeeShop):
    while True:
        print("\nCUSTOMER: 1) View menu  2) Place order  3) Check status  0) Back")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                show_menu(shop)
            elif choice == "2":
                show_menu(shop)
                selections = []
                print("Enter drinks one at a time. Enter 0 when finished.")
                while True:
                    item_id = ask_int("Drink ID (0 to submit): ")
                    if item_id == 0:
                        break
                    qty = ask_int("Quantity: ")
                    selections.append((item_id, qty))
                order = shop.place_order(selections)
                print(f"Order #{order.order_id} received! Status: {order.status}; Total: ${order.total:.2f}")
            elif choice == "3":
                order = shop.get_order(ask_int("Order number: "))
                print(f"Order #{order.order_id}: {order.status}")
            elif choice == "0":
                return
            else:
                print("Please select a listed option.")
        except ValueError as exc:
            print(f"Error: {exc}")



def barista_menu(shop: CoffeeShop):
    while True:
        print("\nBARISTA: 1) View orders  2) Update status  0) Back")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                if not shop.orders:
                    print("No orders yet.")
                for order in shop.orders.values():
                    print(f"\nOrder #{order.order_id}: {order.status}")
                    for name, qty, price in order.items:
                        print(f"  {qty} x {name} - ${price * qty:.2f}")
                    print(f"Total: ${order.total:.2f}")
            elif choice == "2":
                order = shop.advance_order(ask_int("Order number: "))
                print(f"Order #{order.order_id}: {order.status}")
            elif choice == "0":
                return
            else:
                print("Please select a listed option.")
        except ValueError as exc:
            print(f"Error: {exc}")


def manager_menu(shop: CoffeeShop):
    while True:
        print("\nMANAGER: 1) View menu  2) Add drink  3) Update price")
        print("4) Change availability  5) Sales summary  0) Back")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                show_menu(shop, include_unavailable=True)
            elif choice == "2":
                name = input("Drink name: ")
                item = shop.add_item(name, ask_price("Price: $"))
                print(f"Added {item.name} (ID {item.item_id}) at ${item.price:.2f}.")
            elif choice == "3":
                show_menu(shop, include_unavailable=True)
                item_id = ask_int("Drink ID: ")
                shop.update_price(item_id, ask_price("New price: $"))
                print("Price updated.")
            elif choice == "4":
                show_menu(shop, include_unavailable=True)
                item = shop.toggle_availability(ask_int("Drink ID: "))
                print(f"{item.name}: {'Available' if item.available else 'Sold out'}")
            elif choice == "5":
                shop.show_summary()
            elif choice == "0":
                return
            else:
                print("Please select a listed option.")
        except ValueError as exc:
            print(f"Error: {exc}")


def main():
    shop = CoffeeShop()
    print('Welcome to the Campus Coffee Shop!')
    while True:
        print('\n1. Customer\n2. Barista\n3. Manager\n4. Exit')
        choice = input('Select an option: ').strip()
        if choice == '1':
            customer_menu(shop)
        elif choice == '2':
            barista_menu(shop)
        elif choice == '3':
            manager_menu(shop)
        elif choice == '4':
            print('Thank you for visiting!')
            break
        else:
            print('Invalid option. Please enter 1, 2, 3, or 4.')


if __name__ == '__main__':
    main()
