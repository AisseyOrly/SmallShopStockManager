"""Manages products, stock operations, and sales transactions."""


from models import Product, SaleItem, Sale
from storage import StorageManager
from uuid import uuid4

class ShopManager:

    def __init__(self):
        self.storage = StorageManager()
        self.products = self.storage.load_products()
        self.sales = self.storage.load_sales()

    def register_product(self, name, selling_price,
                         stock_quantity, minimum_stock):

        if not name.strip():
            raise ValueError("Product name cannot be empty.")

        if not isinstance(selling_price, int) or isinstance(selling_price, bool):
            raise ValueError("Selling price must be an integer.")

        if selling_price <= 0:
            raise ValueError("Selling price must be greater than zero.")

        if not isinstance(stock_quantity, int) or isinstance(stock_quantity, bool):
            raise ValueError("Stock quantity must be an integer.")

        if stock_quantity < 0:
            raise ValueError("Stock quantity cannot be negative.")

        if not isinstance(minimum_stock, int) or isinstance(minimum_stock, bool):
            raise ValueError("Minimum stock must be an integer.")

        if minimum_stock < 0:
            raise ValueError("Minimum stock cannot be negative.")

        product_id = "P" + uuid4().hex[:6].upper()

        product = Product(
            product_id,
            name.strip(),
            selling_price,
            stock_quantity,
            minimum_stock
        )

        self.products.append(product)
        self.storage.save_products(self.products)

        return product

    def get_all_products(self):
        return self.products.copy()

    def search_product(self, search_term):
        search_term = search_term.strip().lower()

        if not search_term:
            return []

        return [
            product for product in self.products
            if search_term in product.product_id.lower()
            or search_term in product.name.lower()
        ]

    def update_product(self, product_id, name=None,
                       selling_price=None, minimum_stock=None):

        product = next(
            (p for p in self.products if p.product_id == product_id),
            None
        )

        if product is None:
            raise ValueError("Product not found.")

        if name is not None:
            if not name.strip():
                raise ValueError("Product name cannot be empty.")
            product.name = name.strip()

        if selling_price is not None:
            if not isinstance(selling_price, int) or isinstance(selling_price, bool):
                raise ValueError("Selling price must be an integer.")

            if selling_price <= 0:
                raise ValueError("Selling price must be greater than zero.")

            product.selling_price = selling_price

        if minimum_stock is not None:
            if not isinstance(minimum_stock, int) or isinstance(minimum_stock, bool):
                raise ValueError("Minimum stock must be an integer.")

            if minimum_stock < 0:
                raise ValueError("Minimum stock cannot be negative.")

            product.minimum_stock = minimum_stock

        self.storage.save_products(self.products)

        return product

    def restock_product(self, product_id, quantity):

        product = next(
            (p for p in self.products if p.product_id == product_id),
            None
        )

        if product is None:
            raise ValueError("Product not found.")

        product.add_stock(quantity)

        self.storage.save_products(self.products)

        return product

    def record_sale(self, items):

        if not items:
            raise ValueError("A sale must contain at least one item.")

        quantities = {}

        for product_id, quantity in items:

            if not isinstance(quantity, int) or isinstance(quantity, bool):
                raise ValueError("Sale quantity must be an integer.")

            if quantity <= 0:
                raise ValueError("Sale quantity must be greater than zero.")

            quantities[product_id] = (
                quantities.get(product_id, 0) + quantity
            )

        sale_items = []

        for product_id, quantity in quantities.items():

            product = next(
                (p for p in self.products
                 if p.product_id == product_id),
                None
            )

            if product is None:
                raise ValueError(f"Product {product_id} not found.")

            if quantity > product.stock_quantity:
                raise ValueError(
                    f"Insufficient stock for {product.name}."
                )

            sale_item = SaleItem(
                product_id=product.product_id,
                product_name=product.name,
                quantity=quantity,
                unit_price=product.selling_price
            )

            sale_items.append(sale_item)

        for sale_item in sale_items:

            product = next(
                p for p in self.products
                if p.product_id == sale_item.product_id
            )

            product.stock_quantity -= sale_item.quantity

        sale = Sale.create(
            "S" + uuid4().hex[:6].upper(),
            sale_items
        )

        self.sales.append(sale)

        self.storage.save_products(self.products)
        self.storage.save_sales(self.sales)

        return sale

    def get_low_stock_products(self):
        return [
            product for product in self.products
            if product.is_low_stock()
        ]