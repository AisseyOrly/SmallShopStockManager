
"""Contains automated tests for the shop manager and security modules."""


import unittest

from shop_manager import ShopManager
from security import SecurityManager


class FakeStorage:

    def __init__(self):
        self.users = []
        self.products = []
        self.sales = []

    def save_products(self, products):
        self.products = products.copy()

    def save_sales(self, sales):
        self.sales = sales.copy()

    def load_users(self):
        return self.users.copy()

    def save_users(self, users):
        self.users = users.copy()


class TestShopManager(unittest.TestCase):

    def setUp(self):
        self.shop = ShopManager.__new__(ShopManager)
        self.shop.storage = FakeStorage()
        self.shop.products = []
        self.shop.sales = []

        self.product = self.shop.register_product(
            "Sugar", 5000, 20, 5
        )

    def test_register_product(self):
        self.assertEqual(self.product.name, "Sugar")
        self.assertEqual(self.product.selling_price, 5000)
        self.assertEqual(self.product.stock_quantity, 20)

    def test_search_product(self):
        result = self.shop.search_product("Sugar")
        self.assertEqual(len(result), 1)

    def test_restock_product(self):
        self.shop.restock_product(self.product.product_id, 10)
        self.assertEqual(self.product.stock_quantity, 30)

    def test_record_sale(self):
        sale = self.shop.record_sale([
            (self.product.product_id, 5)
        ])

        self.assertEqual(self.product.stock_quantity, 15)
        self.assertEqual(sale.calculate_total(), 25000)

    def test_insufficient_stock(self):
        with self.assertRaises(ValueError):
            self.shop.record_sale([
                (self.product.product_id, 50)
            ])

        self.assertEqual(self.product.stock_quantity, 20)

    def test_low_stock_detection(self):
        self.product.stock_quantity = 5

        low_stock = self.shop.get_low_stock_products()

        self.assertEqual(len(low_stock), 1)


class TestSecurityManager(unittest.TestCase):

    def setUp(self):
        self.security = SecurityManager.__new__(SecurityManager)
        self.security.storage = FakeStorage()

    def test_create_user(self):
        result = self.security.create_user("admin", "password123")

        self.assertTrue(result)
        self.assertEqual(len(self.security.storage.users), 1)

    def test_authenticate_user(self):
        self.security.create_user("admin", "password123")

        result = self.security.authenticate(
            "admin", "password123"
        )

        self.assertTrue(result)

    def test_reject_wrong_password(self):
        self.security.create_user("admin", "password123")

        result = self.security.authenticate(
            "admin", "wrongpassword"
        )

        self.assertFalse(result)

    def test_duplicate_username(self):
        self.security.create_user("admin", "password123")

        with self.assertRaises(ValueError):
            self.security.create_user("admin", "anotherpassword")


if __name__ == "__main__":
    unittest.main()
