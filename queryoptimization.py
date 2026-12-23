import sqlite3

conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

cursor.execute("PRAGMA foreign_keys = ON")


print("\n1. Creating Index on orders.customer_id")

cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_orders_customer_id
ON orders(customer_id)
""")

print("Index created successfully!")


print("\n2. Analyzing Query Using EXPLAIN QUERY PLAN")

query = """
SELECT customers.name, orders.amount
FROM customers
JOIN orders
ON customers.customer_id = orders.customer_id
WHERE orders.customer_id = 1
"""

cursor.execute("EXPLAIN QUERY PLAN " + query)

for row in cursor.fetchall():
    print(row)


print("\n3. Optimized JOIN Query")

optimized_query = """
SELECT c.name, o.amount
FROM orders AS o
JOIN customers AS c
ON o.customer_id = c.customer_id
WHERE o.customer_id = ?
"""

cursor.execute(optimized_query, (1,))

for row in cursor.fetchall():
    print(row)


print("\n4. Available Indexes")

cursor.execute("""
SELECT name, tbl_name
FROM sqlite_master
WHERE type = 'index'
""")

for row in cursor.fetchall():
    print(row)


conn.close()

print("\nQuery Optimization Completed!")
