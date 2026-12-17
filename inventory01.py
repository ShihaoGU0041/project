"""Inventory list and CRUD operations for products."""

from product01 import Product


class Inventory:
    """Manage products in a list and keep product IDs unique."""

    def __init__(self):
        self._products = []
        self._next_id = 0

    @property
    def products(self):
        return list(self._products)

    def add(self, name, category, price, quantity):
        self._next_id += 1
        product = Product(self._next_id, name, category, price, quantity)
        self._products.append(product)
        return product

    def find(self, product_id):
        return next((p for p in self._products if p.id == product_id), None)

    def search(self, keyword):
        keyword = keyword.lower()
        return [p for p in self._products
                if keyword in p.name.lower() or keyword in p.category.lower()]

    def edit(self, product_id, name, category, price, quantity):
        product = self.find(product_id)
        if product is None:
            return None
        checked = Product(product.id, name, category, price, quantity)
        product.name = checked.name
        product.category = checked.category
        product.price = checked.price
        product.quantity = checked.quantity
        return product

    def remove(self, product_id):
        product = self.find(product_id)
        if product is not None:
            self._products.remove(product)
        return product

    def total_value(self):
        return sum(p.price * p.quantity for p in self._products)