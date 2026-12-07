"""Handles saving and loading application data from JSON files."""


import json
from pathlib import Path
from dataclasses import asdict

from models import Product, Sale, SaleItem


class StorageManager:

    def __init__(self):
        self.data_folder = Path(__file__).parent / "data"

        self.data_folder.mkdir(exist_ok=True)

        self.products_file = self.data_folder / "products.json"
        self.sales_file = self.data_folder / "sales.json"
        self.users_file = self.data_folder / "users.json"
        self.audit_file = self.data_folder / "audit_log.json"

        self.initialize_files()

    def initialize_files(self):
        files = [
            self.products_file,
            self.sales_file,
            self.users_file,
            self.audit_file
        ]

        for file in files:
            if not file.exists():
                self.save_json(file, [])

    def save_json(self, file_path, data):
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load_json(self, file_path):
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                return json.load(file)

        except json.JSONDecodeError as error:
            raise ValueError(
                f"The file {file_path.name} contains invalid JSON."
            ) from error

    def save_products(self, products):
        data = [asdict(product) for product in products]
        self.save_json(self.products_file, data)

    def load_products(self):
        data = self.load_json(self.products_file)

        return [Product(**item) for item in data]

    def save_sales(self, sales):
        data = [asdict(sale) for sale in sales]
        self.save_json(self.sales_file, data)

    def load_sales(self):
        data = self.load_json(self.sales_file)

        sales = []

        for item in data:
            sale_items = [
                SaleItem(**sale_item)
                for sale_item in item["items"]
            ]

            sale = Sale(
                sale_id=item["sale_id"],
                sale_date=item["sale_date"],
                items=sale_items
            )

            sales.append(sale)

        return sales

    def save_users(self, users):
        self.save_json(self.users_file, users)

    def load_users(self):
        return self.load_json(self.users_file)

    def save_audit_logs(self, logs):
        self.save_json(self.audit_file, logs)

    def load_audit_logs(self):
        return self.load_json(self.audit_file)