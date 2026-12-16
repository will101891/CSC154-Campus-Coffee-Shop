"""Campus Coffee Shop Ordering System — CSC-154 Stage 6: Persistent storage and validation.

The application saves menu changes and orders to a local JSON file.
No accounts, real payments, or external services are used.
"""

from dataclasses import dataclass
import json
from pathlib import Path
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
    def __init__(self, data_path=None):
        self.data_path = Path(data_path) if data_path is not None else None
        self.menu = {
            1: MenuItem(1, "Coffee", Decimal("2.50")),
            2: MenuItem(2, "Latte", Decimal("4.25")),
            3: MenuItem(3, "Cappuccino", Decimal("4.00")),
            4: MenuItem(4, "Hot Chocolate", Decimal("3.25")),
        }
        self.orders = {}
        self.next_order_id = 1001
        if self.data_path is not None and self.data_path.exists():
            self.load()

    def load(self):
        data = json.loads(self.data_path.read_text(encoding="utf-8"))
        self.menu = {m["item_id"]: MenuItem(m["item_id"], m["name"], validate_price(Decimal(m["price"])), m["available"]) for m in data["menu"]}
        self.orders = {o["order_id"]: Order(o["order_id"], [(name, qty, Decimal(price)) for name, qty, price in o["items"]], o["status"]) for o in data["orders"]}
        self.next_order_id = max(self.orders, default=1000) + 1

    def save(self):
        if self.data_path is None:
            return
        data = {
            "menu": [dict(item_id=m.item_id, name=m.name, price=str(m.price), available=m.available) for m in self.menu.values()],
            "orders": [dict(order_id=o.order_id, items=[(n, q, str(p)) for n, q, p in o.items], status=o.status) for o in self.orders.values()],
        }
        temp = self.data_path.with_suffix(".tmp")
        try:
            temp.write_text(json.dumps(data, indent=2), encoding="utf-8")
            temp.replace(self.data_path)
        except OSError as exc:
            raise OSError("Could not save data; check file permissions and disk space.") from exc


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
        self.save()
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
        self.save()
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
        self.save()
        return item

    def update_price(self, item_id: int, price: Decimal):
        self.get_item(item_id).price = validate_price(price)
        self.save()

    def toggle_availability(self, item_id: int) -> MenuItem:
        item = self.get_item(item_id)
        item.available = not item.available
        self.save()
        return item

    def show_summary(self):
        print("\n--- Saved Sales and Order Summary ---")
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
                    try:
                        item_id = ask_int("Drink ID (0 to submit): ")
                        if item_id == 0:
                            break
                        item = shop.get_item(item_id)
                        if not item.available:
                            raise ValueError(f"{item.name} is unavailable.")
                        qty = ask_int("Quantity: ")
                        if qty <= 0:
                            raise ValueError("Quantity must be a positive whole number.")
                        selections.append((item_id, qty))
                    except ValueError as exc:
                        print(f"Error: {exc}")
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
    shop = CoffeeShop(Path(__file__).resolve().with_name("coffee_shop_data.json"))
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
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print('\nApplication closed.')
    except (OSError, ValueError, KeyError, TypeError, InvalidOperation) as exc:
        print(f'Application stopped: {exc}. Check your saved data before restarting.')
