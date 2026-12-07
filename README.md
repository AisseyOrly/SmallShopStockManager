# Small Shop Stock Manager

## 1. Project Description

The Small Shop Stock Manager is a Python-based application designed to help small shop owners manage their products, stock levels, and sales.

The system allows an administrator to register products, update product information, monitor stock, record sales, and generate reports. It uses JSON files to store information so that data remains available even after the application is closed.

## 2. Project Objectives

The main objectives of this project are to:

- Simplify product and inventory management.
- Keep track of available stock quantities.
- Record sales and automatically update stock levels.
- Identify products that need restocking.
- Generate daily sales and inventory reports.
- Protect the system through administrator authentication.
- Maintain records of important activities.

## 3. Main Features

1. **Administrator Login:** Allows authorized users to access the system.
2. **Product Registration:** Allows the administrator to add new products.
3. **Product Management:** Allows users to view, search, and update product information.
4. **Stock Replenishment:** Allows users to increase product quantities.
5. **Sales Management:** Records sales and automatically reduces available stock.
6. **Low-Stock Alerts:** Identifies products whose stock has reached or fallen below the minimum stock level.
7. **Daily Sales Report:** Displays daily transactions, total items sold, and total revenue.
8. **Inventory Report:** Displays product quantities, inventory value, and low-stock products.
9. **Audit Logs:** Keeps a record of important activities performed in the application.
10. **Data Persistence:** Stores information in JSON files.

## 4. Technologies Used

- **Python:** Main programming language.
- **JSON:** Used for data storage.
- **Object-Oriented Programming (OOP):** Used to organize the system into classes and objects.
- **Visual Studio Code:** Development environment.

## 5. Project Structure

```text
SmallShopStockManager/
│
├── main.py
├── models.py
├── shop_manager.py
├── storage.py
├── security.py
├── reports.py
├── audit.py
├── tests.py
├── README.md
│
├── data/
│   ├── products.json
│   ├── sales.json
│   ├── users.json
│   └── audit_log.json
│
└└── docs/
    ├── requirements.md
    ├── Requirements_Engineering.docx
    
```

### Description of the Modules

- **main.py:** Controls the application and displays the main menu.
- **models.py:** Defines the main classes, including Product, Sale, and SaleItem.
- **shop_manager.py:** Handles product management, stock operations, and sales.
- **storage.py:** Handles saving and loading information from JSON files.
- **security.py:** Handles administrator account creation, password hashing, and authentication.
- **reports.py:** Generates daily sales and inventory reports.
- **audit.py:** Records and retrieves application activities.
- **tests.py:** Contains automated tests used to verify important system functions.

## 6. Business Rules

The application follows these business rules:

1. Every product must have a unique product ID.
2. A product name cannot be empty.
3. The selling price must be greater than zero.
4. Stock quantity cannot be negative.
5. Minimum stock quantity cannot be negative.
6. Restocking quantities must be greater than zero.
7. Sale quantities must be positive whole numbers.
8. A sale cannot be completed if the requested quantity exceeds available stock.
9. Stock quantities must automatically decrease after a successful sale.
10. Stock quantities must increase after successful replenishment.
11. A product is considered low in stock when its available quantity is less than or equal to its minimum stock level.
12. Only authenticated administrators can access the application.
13. Important activities must be recorded in the audit log.
14. Product and sales information must remain saved after the application closes.

## 7. Installation and Execution

### Requirements

- Python 3 installed on your computer.
- Visual Studio Code or another Python-compatible editor.

### Running the Application

1. Open the project folder in Visual Studio Code.
2. Open the terminal.
3. Navigate to the project directory.
4. Run the following command:

```bash
python main.py
```

5. On the first launch, create an administrator username and password.
6. Log in to access the main menu.

### Running Automated Tests

To execute the automated tests, run:

```bash
python -m unittest tests.py -v
```

The test results indicate whether the tested functions are working correctly.

## 8. Example Session

The following is an example of how an administrator can use the application.

```text
WELCOME TO AÏKE

=== FIRST ADMINISTRATOR SETUP ===
Create username: admin
Create password: ********
Confirm password: ********

Administrator account created successfully.

=== ADMIN LOGIN ===
Username: admin
Password: ********

Welcome back to AÏKE Shop!

===  AÏKE SHOP — MANAGEMENT SYSTEM ===

1. Register a product
2. View all products
3. Search for a product
4. Update product information
5. Restock a product
6. Record a sale
7. View low-stock products
8. Daily sales report
9. Inventory report
10. View audit logs
11. Logout
0. Exit

Choice: 1

=== REGISTER PRODUCT ===
Product name: Sugar
Selling price: 5000
Stock quantity: 20
Minimum stock: 5

Product added successfully!
Product ID: P123ABC

Choice: 6

=== RECORD A SALE ===
Enter product ID: P123ABC
Quantity sold: 5

Sale recorded successfully!

TOTAL: 25000 BIF
```

*Note: The product ID and session details above are illustrative examples.*

## 9. Data Storage

The application uses JSON files to store its information.

- `products.json`: Stores product details and stock quantities.
- `sales.json`: Stores sales transactions and their items.
- `users.json`: Stores administrator account information, including password hashes and salts.
- `audit_log.json`: Stores records of important activities.

The JSON files are initialized automatically when the application starts if they do not already exist.

## 10. Security

The application includes a basic authentication system to restrict access to authorized administrators.

Passwords are not stored as plain text. Instead, the system uses password hashing with PBKDF2 and randomly generated salts.

The application also records important activities through its audit logging module.

## 11. Limitations

The current version of the application has some limitations:

- It is a console-based application and does not have a graphical user interface.
- It is designed for a single administrator rather than multiple user roles.
- It does not support online payments or barcode scanning.
- Reports are displayed in the terminal and are not exported to external files.

## 12. Conclusion

The Small Shop Stock Manager provides a simple solution for managing the daily inventory and sales activities of a small shop.

Through modular programming, object-oriented design, JSON data storage, authentication, and automated testing, the project demonstrates the application of Python programming concepts and software engineering principles to a practical problem.

## 13. Submission Details

**Group Members:**
- Aïssey Orly NGABIRANO — Registration Number: [OUB/BSEN/2024/0014]
- Keira KIMANA — Registration Number: [OUB/BSEN/2024/0014]

**Submission Date:** 7 December 2026
