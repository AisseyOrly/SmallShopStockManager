"""Generates daily sales and inventory reports."""


from datetime import date
from storage import StorageManager


class ReportManager:

    def __init__(self):
        self.storage = StorageManager()

    def generate_daily_sales_report(self, report_date=None):

        if report_date is None:
            report_date = date.today().isoformat()

        sales = self.storage.load_sales()

        daily_sales = [
            sale for sale in sales
            if sale.sale_date.startswith(report_date)
        ]

        total_revenue = sum(
            sale.calculate_total() for sale in daily_sales
        )

        total_items_sold = sum(
            item.quantity
            for sale in daily_sales
            for item in sale.items
        )

        return {
            "date": report_date,
            "transactions": daily_sales,
            "total_transactions": len(daily_sales),
            "total_revenue": total_revenue,
            "total_items_sold": total_items_sold
        }

    def generate_inventory_report(self):

        products = self.storage.load_products()

        total_products = len(products)

        total_units = sum(
            product.stock_quantity for product in products
        )

        inventory_value = sum(
            product.selling_price * product.stock_quantity
            for product in products
        )

        low_stock_products = [
            product for product in products
            if product.is_low_stock()
        ]

        return {
            "total_products": total_products,
            "total_units": total_units,
            "inventory_value": inventory_value,
            "low_stock_products": low_stock_products,
            "products": products
        }