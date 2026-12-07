
"""Defines the main data models used by the shop manager."""


from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class Product:
    product_id: str
    name: str
    selling_price: int
    stock_quantity: int
    minimum_stock: int

    def is_low_stock(self):
        return self.stock_quantity <= self.minimum_stock

    def add_stock(self, quantity):
        if not isinstance(quantity, int) or isinstance(quantity, bool):
            raise ValueError("Stock quantity must be an integer.")

        if quantity <= 0:
            raise ValueError("Restock quantity must be greater than zero.")

        self.stock_quantity += quantity

@dataclass
class SaleItem:
    product_id: str
    product_name: str
    quantity: int
    unit_price: int

    def subtotal(self):
        return self.quantity * self.unit_price

@dataclass
class Sale:
    sale_id: str
    sale_date: str
    items: list = field(default_factory=list)

    def calculate_total(self):
        return sum(item.subtotal() for item in self.items)

    def add_item(self, item):
        if not isinstance(item, SaleItem):
            raise TypeError("Only SaleItem objects can be added.")

        self.items.append(item)

    @classmethod
    def create(cls, sale_id, items):
        return cls(
            sale_id=sale_id,
            sale_date=datetime.now().isoformat(timespec="seconds"),
            items=list(items)
        )