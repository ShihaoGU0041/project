"""Console menu and input handling for the SHOP application."""

from math import isfinite

from inventory import Inventory

MENU = ("\n=== SHOP v1 ===\n"
        "1. Add product      5. Delete product\n"
        "2. View all         6. Search by name\n"
        "3. View details     7. Summary\n"
        "4. Edit product     0. Exit\n")


def ask(prompt, cast, valid):
    while True:
        try:
            value = cast(input(prompt))
            if valid(value):
                return value
        except ValueError:
            pass
        print("Invalid input. Please try again.")


def select(inventory, prompt):
    product = inventory.find(ask(prompt, int, lambda value: value > 0))
    if product is None:
        print("Product not found.")
    return product


def add_product(inventory):
    name = ask("Name: ", str.strip, bool)
    price = ask("Price: ", float, lambda value: value > 0 and isfinite(value))
    quantity = ask("Quantity: ", int, lambda value: value >= 0)
    print(f"Added {inventory.add(name, price, quantity)}.")


def show_products(inventory):
    print("\n".join(map(str, inventory.products)) or "No products in the shop.")


def view_product(inventory):
    product = select(inventory, "Product ID to view: ")
    if product:
        print(f"ID: {product.id} | Name: {product.name} | Price: ${product.price:.2f}")
        print(
            f"Qty: {product.quantity} | Stock value: "
            f"${product.price * product.quantity:.2f}"
        )


def edit_product(inventory):
    product = select(inventory, "Product ID to edit: ")
    if product:
        name = ask("New name: ", str.strip, bool)
        price = ask("New price: ", float, lambda value: value > 0 and isfinite(value))
        quantity = ask("New quantity: ", int, lambda value: value >= 0)
        print(f"Updated {inventory.edit(product.id, name, price, quantity)}.")


def delete_product(inventory):
    product = select(inventory, "Product ID to delete: ")
    if product:
        inventory.remove(product.id)
        print(f"Deleted {product}.")


def search_products(inventory):
    keyword = ask("Name contains: ", str.strip, bool)
    matches = inventory.search(keyword)
    print("\n".join(map(str, matches)) if matches else "No matching products.")


def show_summary(inventory):
    products = inventory.products
    print(
        f"Products: {len(products)} | Units: {sum(p.quantity for p in products)} | "
        f"Stock value: ${inventory.total_value():.2f}"
    )


def run():
    inventory = Inventory()
    actions = {
        "1": add_product, "2": show_products, "3": view_product,
        "4": edit_product, "5": delete_product, "6": search_products,
        "7": show_summary
    }
    while True:
        choice = input(MENU + "Choose an option: ").strip()
        if choice == "0":
            break
        if choice in actions:
            actions[choice](inventory)
        else:
            print("Invalid option. Please try again.")
    print("Goodbye.")


print("Hello World")
print("Hello World")
