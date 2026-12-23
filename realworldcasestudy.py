import sqlite3

conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

cursor.execute("PRAGMA foreign_keys = ON")


cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    city TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date TEXT,
    amount REAL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT,
    price REAL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS order_items (
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
)
""")

cursor.execute("SELECT COUNT(*) FROM customers")

if cursor.fetchone()[0] == 0:
    customers = [
        (1, "Rahul", "Surat"),
        (2, "Priya", "Mumbai"),
        (3, "Amit", "Ahmedabad"),
        (4, "Neha", "Surat"),
        (5, "Raj", "Vadodara")
    ]

    cursor.executemany(
        "INSERT INTO customers VALUES (?, ?, ?)", customers
    )

cursor.execute("SELECT COUNT(*) FROM orders")

if cursor.fetchone()[0] == 0:
    orders = [
        (101, 1, "2026-01-10", 30000),
        (102, 1, "2026-02-15", 25000),
        (103, 2, "2026-01-20", 40000),
        (104, 3, "2026-02-10", 15000),
        (105, 4, "2026-03-05", 60000)
    ]

    cursor.executemany(
        "INSERT INTO orders VALUES (?, ?, ?, ?)", orders
    )

cursor.execute("SELECT COUNT(*) FROM products")

if cursor.fetchone()[0] == 0:
    products = [
        (1, "Laptop", 50000),
        (2, "Mobile", 20000),
        (3, "Keyboard", 1500),
        (4, "Mouse", 800),
        (5, "Monitor", 12000)
    ]

    cursor.executemany(
        "INSERT INTO products VALUES (?, ?, ?)", products
    )

cursor.execute("SELECT COUNT(*) FROM order_items")

if cursor.fetchone()[0] == 0:
    order_items = [
        (101, 1, 1),
        (101, 3, 2),
        (102, 2, 1),
        (102, 4, 2),
        (103, 1, 1),
        (103, 5, 1),
        (104, 3, 3),
        (105, 1, 1),
        (105, 2, 1)
    ]

    cursor.executemany(
        "INSERT INTO order_items VALUES (?, ?, ?)", order_items
    )

conn.commit()


print("\n1. Total Orders Per Customer")

cursor.execute("""
SELECT customers.name, COUNT(orders.order_id)
FROM customers
LEFT JOIN orders
ON customers.customer_id = orders.customer_id
GROUP BY customers.customer_id, customers.name
""")

for row in cursor.fetchall():
    print(row)


print("\n2. Customers Who Never Placed an Order")

cursor.execute("""
SELECT customers.name
FROM customers
LEFT JOIN orders
ON customers.customer_id = orders.customer_id
WHERE orders.order_id IS NULL
""")

for row in cursor.fetchall():
    print(row)


print("\n3. Highest Selling Product")

cursor.execute("""
SELECT products.product_name,
       SUM(order_items.quantity) AS total_sold
FROM products
INNER JOIN order_items
ON products.product_id = order_items.product_id
GROUP BY products.product_id, products.product_name
ORDER BY total_sold DESC
LIMIT 1
""")

for row in cursor.fetchall():
    print(row)


print("\n4. Monthly Sales Report")

cursor.execute("""
SELECT strftime('%Y-%m', order_date) AS month,
       SUM(amount) AS total_sales
FROM orders
GROUP BY strftime('%Y-%m', order_date)
ORDER BY month
""")

for row in cursor.fetchall():
    print(row)


print("\n5. Customers With Total Purchase > 50000")

cursor.execute("""
SELECT customers.name,
       SUM(orders.amount) AS total_purchase
FROM customers
INNER JOIN orders
ON customers.customer_id = orders.customer_id
GROUP BY customers.customer_id, customers.name
HAVING SUM(orders.amount) > 50000
""")

for row in cursor.fetchall():
    print(row)


print("\n6. Top 3 Cities By Revenue")

cursor.execute("""
SELECT customers.city,
       SUM(orders.amount) AS total_revenue
FROM customers
INNER JOIN orders
ON customers.customer_id = orders.customer_id
GROUP BY customers.city
ORDER BY total_revenue DESC
LIMIT 3
""")

for row in cursor.fetchall():
    print(row)


conn.close()

print("\nE-Commerce Database Operations Completed!")
