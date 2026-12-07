
"""Controls the application flow, login, and main menu."""


from getpass import getpass

from security import SecurityManager
from shop_manager import ShopManager
from reports import ReportManager
from audit import AuditManager

security = SecurityManager()
shop = ShopManager()
reports = ReportManager()
audit = AuditManager()


def setup_admin():

    users = security.storage.load_users()

    if users:
        return

    print("\n=== FIRST ADMINISTRATOR SETUP ===")

    username = input("Create username: ").strip()

    while not username:
        print("Username cannot be empty.")
        username = input("Create username: ").strip()

    while True:
        password = getpass("Create password: ")

        if len(password) < 8:
            print("Password must contain at least 8 characters.")
            continue

        confirm_password = getpass("Confirm password: ")

        if password != confirm_password:
            print("Passwords do not match.")
            continue

        break

    security.create_user(username, password)

    audit.log_activity(
        "ADMIN CREATED",
        f"Administrator account '{username}' was created."
    )

    print("Administrator account created successfully.")


def login():

    print("\n=== ADMIN LOGIN ===")

    for attempt in range(3):

        username = input("Username: ").strip()
        password = getpass("Password: ")

        if security.authenticate(username, password):

            audit.log_activity(
                "LOGIN SUCCESS",
                f"Administrator '{username}' logged in."
            )

            print("\nWelcome back to AÏKE Shop!")
            return True

        audit.log_activity(
            "LOGIN FAILED",
            f"Failed login attempt for username '{username}'."
        )

        print("Invalid username or password.")

    print("Maximum login attempts reached.")
    return False


def display_menu():

    print("\n" + "=" * 40)
    print("       AÏKE SHOP — MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Register a product")
    print("2. View all products")
    print("3. Search for a product")
    print("4. Update product information")
    print("5. Restock a product")
    print("6. Record a sale")
    print("7. View low-stock products")
    print("8. Daily sales report")
    print("9. Inventory report")
    print("10. View audit logs")
    print("11. Logout")
    print("0. Exit")
    print("=" * 40)


def main_menu():

    while True:

        display_menu()

        choice = input("Choose an option: ").strip()

        if choice == "1":
             register_product_menu()

        elif choice == "2":
            view_products_menu()

        elif choice == "3":
             search_product_menu()

        elif choice == "4":
             update_product_menu()

        elif choice == "5":
            restock_product_menu()

        elif choice == "6":
             record_sale_menu()

        elif choice == "7":
            view_low_stock_menu()

        elif choice == "8":
            daily_sales_report_menu()

        elif choice == "9":
            inventory_report_menu()

        elif choice == "10":
            view_audit_logs_menu()

        elif choice == "11":
            print("Logging out...")
            return

        elif choice == "0":
            print("Exiting application...")
            exit()

        else:
            print("Invalid choice. Please try again.")


def register_product_menu():

    print("\n=== REGISTER NEW PRODUCT ===")

    name = input("Product name: ").strip()

    try:
        selling_price = int(input("Selling price (BIF): "))
        stock_quantity = int(input("Initial stock quantity: "))
        minimum_stock = int(input("Minimum stock level: "))

        product = shop.register_product(
            name,
            selling_price,
            stock_quantity,
            minimum_stock
        )

        audit.log_activity(
            "PRODUCT REGISTERED",
            f"Product '{product.name}' ({product.product_id}) was registered."
        )

        print("\nProduct added successfully!")
        print("Product ID:", product.product_id)
        print("Product name:", product.name)

    except ValueError as error:
        print("Error:", error)


def view_products_menu():

    print("\n=== PRODUCT INVENTORY ===")

    products = shop.get_all_products()

    if not products:
        print("You haven't added any products yet.")
        return

    print("-" * 75)
    print(f"{'ID':<12}{'NAME':<22}{'PRICE (BIF)':<15}{'STOCK':<10}{'MINIMUM':<10}")
    print("-" * 75)

    for product in products:

        print(
            f"{product.product_id:<12}"
            f"{product.name:<22}"
            f"{product.selling_price:<15}"
            f"{product.stock_quantity:<10}"
            f"{product.minimum_stock:<10}"
        )

    print("-" * 75)        


def search_product_menu():

    print("\n=== SEARCH FOR A PRODUCT ===")

    search_term = input("Enter product ID or name: ").strip()

    results = shop.search_product(search_term)

    if not results:
        print("No matching products found.")
        return

    print("\n=== SEARCH RESULTS ===")
    print("-" * 75)
    print(f"{'ID':<12}{'NAME':<22}{'PRICE (BIF)':<15}{'STOCK':<10}{'MINIMUM':<10}")
    print("-" * 75)

    for product in results:

        print(
            f"{product.product_id:<12}"
            f"{product.name:<22}"
            f"{product.selling_price:<15}"
            f"{product.stock_quantity:<10}"
            f"{product.minimum_stock:<10}"
        )

    print("-" * 75)


def update_product_menu():

    print("\n=== UPDATE PRODUCT ===")

    product_id = input("Enter product ID: ").strip()

    product = next(
        (p for p in shop.products if p.product_id == product_id),
        None
    )

    if product is None:
        print("Product not found.")
        return

    print("\nCurrent product information:")
    print("Name:", product.name)
    print("Selling price:", product.selling_price, "BIF")
    print("Minimum stock level:", product.minimum_stock)

    new_name = input(
        "New name (press Enter to keep current): "
    ).strip()

    price_input = input(
        "New selling price (press Enter to keep current): "
    ).strip()

    minimum_input = input(
        "New minimum stock level (press Enter to keep current): "
    ).strip()

    try:

        new_price = int(price_input) if price_input else None

        new_minimum = int(minimum_input) if minimum_input else None

        updated_product = shop.update_product(
            product_id,
            name=new_name if new_name else None,
            selling_price=new_price,
            minimum_stock=new_minimum
        )

        audit.log_activity(
            "PRODUCT UPDATED",
            f"Product '{updated_product.name}' ({product_id}) was updated."
        )

        print("\nProduct updated successfully!")

    except ValueError as error:
        print("Error:", error)



def restock_product_menu():

    print("\n=== RESTOCK PRODUCT ===")

    product_id = input("Enter product ID: ").strip()

    product = next(
        (p for p in shop.products if p.product_id == product_id),
        None
    )

    if product is None:
        print("Product not found.")
        return

    print("Product:", product.name)
    print("Current stock:", product.stock_quantity)

    try:
        quantity = int(input("Quantity to add: "))

        updated_product = shop.restock_product(product_id, quantity)

        audit.log_activity(
            "STOCK REPLENISHED",
            f"{quantity} units added to '{updated_product.name}' ({product_id})."
        )

        print("\nStock replenished successfully!")
        print("New stock quantity:", updated_product.stock_quantity)

    except ValueError as error:
        print("Error:", error)




def record_sale_menu():

    print("\n=== RECORD A SALE ===")

    items = []

    while True:

        product_id = input(
            "Enter product ID (or press Enter to finish): "
        ).strip()

        if not product_id:
            break

        product = next(
            (p for p in shop.products if p.product_id == product_id),
            None
        )

        if product is None:
            print("Product not found. Please try again.")
            continue

        print("Product:", product.name)
        print("Available stock:", product.stock_quantity)
        print("Selling price:", product.selling_price, "BIF")

        try:
            quantity = int(input("Quantity sold: "))

            if quantity <= 0:
                print("Error: Quantity must be greater than zero.")
                continue

            if quantity > product.stock_quantity:
                print("Error: Not enough stock available!")
                print("Available stock:", product.stock_quantity)
                continue

            items.append((product_id, quantity))
            print("Product added to sale.")

        except ValueError:
            print("Error: Please enter a valid whole number.")

    if not items:
        print("\nNo items entered. Sale cancelled.")
        return

    try:

        sale = shop.record_sale(items)

        audit.log_activity(
            "SALE RECORDED",
            f"Sale {sale.sale_id} recorded. "
            f"Total: {sale.calculate_total()} BIF."
        )

        print("\nSale recorded successfully!")
        print("Sale ID:", sale.sale_id)

        print("\n--------- SALE RECEIPT ---------")

        for item in sale.items:

            print(
                f"{item.product_name} x {item.quantity} "
                f"= {item.subtotal()} BIF"
            )

        print("--------------------------------")
        print("TOTAL:", sale.calculate_total(), "BIF")
        print("--------------------------------")

    except ValueError as error:
        print("Error:", error)



def view_low_stock_menu():

    print("\n=== LOW-STOCK PRODUCTS ===")

    products = shop.get_low_stock_products()

    if not products:
        print("Great! There are no low-stock products.")
        return

    print("-" * 65)
    print(f"{'ID':<12}{'PRODUCT':<22}{'CURRENT STOCK':<16}{'MINIMUM STOCK':<15}")
    print("-" * 65)

    for product in products:

        print(
            f"{product.product_id:<12}"
            f"{product.name:<22}"
            f"{product.stock_quantity:<16}"
            f"{product.minimum_stock:<15}"
        )

    print("-" * 65)

    print("Total low-stock products:", len(products))

    audit.log_activity(
        "LOW STOCK VIEWED",
        f"{len(products)} low-stock products were viewed."
    )



def daily_sales_report_menu():

    print("\n=== DAILY SALES REPORT ===")

    report = reports.generate_daily_sales_report()

    print("\nReport date:", report["date"])
    print("-" * 50)

    print("Total transactions:", report["total_transactions"])
    print("Total items sold:", report["total_items_sold"])
    print("Total revenue:", report["total_revenue"], "BIF")

    print("-" * 50)

    if not report["transactions"]:
        print("No sales have been recorded today.")

    else:
        print("\nSALE DETAILS")

        for sale in report["transactions"]:

            print("\nSale ID:", sale.sale_id)
            print("Time:", sale.sale_date)

            for item in sale.items:

                print(
                    f"{item.product_name} x {item.quantity} "
                    f"= {item.subtotal()} BIF"
                )

            print("Sale total:", sale.calculate_total(), "BIF")

    print("\n" + "=" * 50)

    audit.log_activity(
        "DAILY REPORT VIEWED",
        f"Daily sales report for {report['date']} was viewed."
    )



def inventory_report_menu():

    print("\n=== INVENTORY REPORT ===")

    report = reports.generate_inventory_report()

    print("\nTOTAL PRODUCTS:", report["total_products"])
    print("TOTAL UNITS IN STOCK:", report["total_units"])
    print("ESTIMATED INVENTORY VALUE:", report["inventory_value"], "BIF")

    print("\n" + "=" * 65)
    print("PRODUCT INVENTORY DETAILS")
    print("=" * 65)

    if not report["products"]:
        print("No products have been registered yet.")

    else:
        print(
            f"{'ID':<12}{'PRODUCT':<22}"
            f"{'PRICE':<12}{'STOCK':<10}{'MINIMUM':<10}"
        )

        print("-" * 65)

        for product in report["products"]:

            print(
                f"{product.product_id:<12}"
                f"{product.name:<22}"
                f"{product.selling_price:<12}"
                f"{product.stock_quantity:<10}"
                f"{product.minimum_stock:<10}"
            )

    print("\n" + "=" * 65)
    print("LOW-STOCK PRODUCTS:", len(report["low_stock_products"]))

    audit.log_activity(
        "INVENTORY REPORT VIEWED",
        "The inventory report was viewed."
    )



def view_audit_logs_menu():

    print("\n=== SYSTEM AUDIT LOGS ===")

    logs = audit.get_all_logs()

    if not logs:
        print("No activities have been recorded yet.")
        return

    print("-" * 80)

    for log in logs:

        print("Date and time:", log["timestamp"])
        print("Activity:", log["action"])
        print("Details:", log["details"])

        print("-" * 80)

    print("Total activities recorded:", len(logs))



def main():

    print("\nWELCOME TO AÏKE SHOP")

    try:
        setup_admin()

        while True:

            if login():

                main_menu()

                print("\nYou have successfully logged out.")

            else:
                print("\nApplication closed.")
                break

    except Exception as error:
        print("\nAn unexpected error occurred.")
        print("Please contact the administrator.")
        print("Error details:", error)


if __name__ == "__main__":
    main()






