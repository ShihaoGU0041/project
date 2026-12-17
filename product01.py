"""Product model with validated private attributes and properties."""

from math import isfinite


class Product:
    """A shop product with an ID, name, category, price, and quantity."""

    def __init__(self, product_id, name, category, price, quantity):
        self.id = product_id
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, value):
        if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
            raise ValueError("Product ID must be a positive integer.")
        self._id = value

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Product name cannot be empty.")
        self._name = value.strip()

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Category cannot be empty.")
        self._category = value.strip()

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if (not isinstance(value, (int, float)) or isinstance(value, bool)
                or not isfinite(value) or value <= 0):
            raise ValueError("Price must be a positive number.")
        self._price = float(value)

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        if not isinstance(value, int) or isinstance(value, bool) or value < 0:
            raise ValueError("Quantity must be a non-negative integer.")
        self._quantity = value

    def __str__(self):
        return (f"[{self.id}] {self.name} | {self.category} | "
                f"${self.price:.2f} | Qty: {self.quantity}")