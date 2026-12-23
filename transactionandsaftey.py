import sqlite3

conn = sqlite3.connect("bank.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts (
    account_no INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    balance REAL NOT NULL
)
""")

cursor.execute("SELECT COUNT(*) FROM accounts")

if cursor.fetchone()[0] == 0:
    cursor.executemany("""
    INSERT INTO accounts VALUES (?, ?, ?)
    """, [
        (101, "Rahul", 10000),
        (102, "Priya", 8000)
    ])

conn.commit()


print("\n1. Starting Transaction")

try:
    conn.execute("BEGIN")

    cursor.execute("""
    INSERT INTO accounts
    VALUES (103, 'Amit', 5000)
    """)

    print("Account inserted successfully!")

    conn.rollback()

    print("Transaction rolled back!")
    print("Inserted account was not saved.")

except sqlite3.Error as e:
    conn.rollback()
    print("Error:", e)


print("\n2. Committing Valid Transaction")

try:
    conn.execute("BEGIN")

    cursor.execute("""
    INSERT INTO accounts
    VALUES (104, 'Neha', 12000)
    """)

    conn.commit()

    print("Transaction committed successfully!")

except sqlite3.Error as e:
    conn.rollback()
    print("Error:", e)


print("\n3. Money Transfer")

sender = 101
receiver = 102
amount = 2000

try:
    conn.execute("BEGIN")

    cursor.execute("""
    SELECT balance FROM accounts
    WHERE account_no = ?
    """, (sender,))

    result = cursor.fetchone()

    if result is None:
        raise ValueError("Sender account not found")

    if result[0] < amount:
        raise ValueError("Insufficient balance")

    cursor.execute("""
    SELECT account_no FROM accounts
    WHERE account_no = ?
    """, (receiver,))

    if cursor.fetchone() is None:
        raise ValueError("Receiver account not found")

    cursor.execute("""
    UPDATE accounts
    SET balance = balance - ?
    WHERE account_no = ?
    """, (amount, sender))

    cursor.execute("""
    UPDATE accounts
    SET balance = balance + ?
    WHERE account_no = ?
    """, (amount, receiver))

    conn.commit()

    print("Money transferred successfully!")
    print("Transferred Amount: Rs.", amount)

except (sqlite3.Error, ValueError) as e:
    conn.rollback()
    print("Transfer failed:", e)
    print("Transaction rolled back!")


print("\n4. Final Account Details")

cursor.execute("SELECT * FROM accounts")

for row in cursor.fetchall():
    print(row)

conn.close()
