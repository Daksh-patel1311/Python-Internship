import sqlite3

conn = sqlite3.connect("user_db.db")
cursor = conn.cursor()

cursor.execute("PRAGMA foreign_keys = ON")


print("\n1. Creating Users Table")

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY,
    name TEXT,
    email TEXT UNIQUE,
    password TEXT NOT NULL
)
""")

print("Users table created successfully!")


print("\n2. Creating Orders Table")

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    user_id INTEGER,
    product_name TEXT,
    amount REAL,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
)
""")

print("Orders table created successfully!")


cursor.execute("SELECT COUNT(*) FROM users")

if cursor.fetchone()[0] == 0:
    users = [
        (1, "Rahul", "rahul@gmail.com", "rahul123"),
        (2, "Priya", "priya@gmail.com", "priya123"),
        (3, "Amit", "amit@gmail.com", "amit123")
    ]

    cursor.executemany("""
    INSERT INTO users (user_id, name, email, password)
    VALUES (?, ?, ?, ?)
    """, users)


cursor.execute("SELECT COUNT(*) FROM orders")

if cursor.fetchone()[0] == 0:
    orders = [
        (101, 1, "Laptop", 50000),
        (102, 1, "Mouse", 1000),
        (103, 2, "Keyboard", 2000),
        (104, 2, "Monitor", 12000),
        (105, 3, "Mobile", 25000)
    ]

    cursor.executemany("""
    INSERT INTO orders
    (order_id, user_id, product_name, amount)
    VALUES (?, ?, ?, ?)
    """, orders)

conn.commit()


print("\n3. Creating Index on Email")

cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_email
ON users(email)
""")

print("Email index created successfully!")


print("\n4. Creating User Order Summary View")

cursor.execute("""
CREATE VIEW IF NOT EXISTS user_order_summary AS
SELECT
    users.user_id,
    users.name,
    users.email,
    COUNT(orders.order_id) AS total_orders,
    COALESCE(SUM(orders.amount), 0) AS total_amount
FROM users
LEFT JOIN orders
ON users.user_id = orders.user_id
GROUP BY users.user_id, users.name, users.email
""")

print("View created successfully!")


print("\n5. User Order Summary")

cursor.execute("""
SELECT * FROM user_order_summary
""")

for row in cursor.fetchall():
    print(row)


conn.close()

print("\nDatabase operations completed successfully!")
