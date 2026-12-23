
import sqlite3

conn = sqlite3.connect("mess_management.db")
cursor = conn.cursor()

cursor.execute("PRAGMA foreign_keys = ON")


cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    phone TEXT UNIQUE,
    room_no TEXT,
    department TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS memberships (
    membership_id INTEGER PRIMARY KEY,
    student_id INTEGER NOT NULL,
    start_date TEXT NOT NULL,
    end_date TEXT,
    monthly_fee REAL NOT NULL,
    status TEXT NOT NULL,
    FOREIGN KEY(student_id) REFERENCES students(student_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS meals (
    meal_id INTEGER PRIMARY KEY,
    meal_date TEXT NOT NULL,
    meal_type TEXT NOT NULL,
    UNIQUE(meal_date, meal_type)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    attendance_id INTEGER PRIMARY KEY,
    student_id INTEGER NOT NULL,
    meal_id INTEGER NOT NULL,
    status TEXT NOT NULL,
    UNIQUE(student_id, meal_id),
    FOREIGN KEY(student_id) REFERENCES students(student_id),
    FOREIGN KEY(meal_id) REFERENCES meals(meal_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS payments (
    payment_id INTEGER PRIMARY KEY,
    student_id INTEGER NOT NULL,
    amount REAL NOT NULL,
    payment_date TEXT NOT NULL,
    payment_mode TEXT,
    FOREIGN KEY(student_id) REFERENCES students(student_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS menu (
    menu_id INTEGER PRIMARY KEY,
    meal_date TEXT NOT NULL,
    meal_type TEXT NOT NULL,
    food_items TEXT NOT NULL,
    UNIQUE(meal_date, meal_type)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    expense_id INTEGER PRIMARY KEY,
    expense_date TEXT NOT NULL,
    category TEXT NOT NULL,
    amount REAL NOT NULL,
    description TEXT
)
""")

cursor.executemany("""
INSERT OR IGNORE INTO students
VALUES (?, ?, ?, ?, ?)
""", [
    (1, "Rahul", "9876543210", "101", "CSE"),
    (2, "Priya", "9876543211", "102", "IT"),
    (3, "Amit", "9876543212", "103", "CSE"),
    (4, "Neha", "9876543213", "104", "ECE"),
    (5, "Raj", "9876543214", "105", "IT")
])

cursor.executemany("""
INSERT OR IGNORE INTO memberships
VALUES (?, ?, ?, ?, ?, ?)
""", [
    (1, 1, "2026-01-01", None, 3000, "Active"),
    (2, 2, "2026-01-01", None, 3000, "Active"),
    (3, 3, "2026-01-01", None, 3000, "Active"),
    (4, 4, "2026-01-01", None, 3000, "Active"),
    (5, 5, "2026-01-01", None, 3000, "Active")
])

cursor.executemany("""
INSERT OR IGNORE INTO meals
VALUES (?, ?, ?)
""", [
    (1, "2026-12-20", "Breakfast"),
    (2, "2026-12-20", "Lunch"),
    (3, "2026-12-20", "Dinner"),
    (4, "2026-12-21", "Breakfast"),
    (5, "2026-12-21", "Lunch"),
    (6, "2026-12-21", "Dinner")
])

cursor.executemany("""
INSERT OR IGNORE INTO attendance
VALUES (?, ?, ?, ?)
""", [
    (1, 1, 1, "Present"),
    (2, 2, 1, "Present"),
    (3, 3, 1, "Absent"),
    (4, 1, 2, "Present"),
    (5, 2, 2, "Present"),
    (6, 4, 2, "Present"),
    (7, 1, 3, "Present"),
    (8, 3, 3, "Present"),
    (9, 2, 4, "Present"),
    (10, 4, 5, "Present")
])

cursor.executemany("""
INSERT OR IGNORE INTO payments
VALUES (?, ?, ?, ?, ?)
""", [
    (1, 1, 3000, "2026-12-01", "UPI"),
    (2, 2, 3000, "2026-12-02", "Cash"),
    (3, 3, 2000, "2026-12-03", "UPI"),
    (4, 4, 3000, "2026-12-04", "Cash"),
    (5, 5, 1500, "2026-12-05", "UPI")
])

cursor.executemany("""
INSERT OR IGNORE INTO menu
VALUES (?, ?, ?, ?)
""", [
    (1, "2026-12-20", "Breakfast", "Poha, Tea"),
    (2, "2026-12-20", "Lunch", "Rice, Dal, Roti"),
    (3, "2026-12-20", "Dinner", "Paneer, Roti"),
    (4, "2026-12-21", "Breakfast", "Idli, Sambar"),
    (5, "2026-12-21", "Lunch", "Rice, Rajma")
])

cursor.executemany("""
INSERT OR IGNORE INTO expenses
VALUES (?, ?, ?, ?, ?)
""", [
    (1, "2026-12-01", "Vegetables", 5000, "Monthly vegetables"),
    (2, "2026-12-05", "Grocery", 8000, "Rice and wheat"),
    (3, "2026-12-10", "Gas", 3000, "Cooking gas"),
    (4, "2026-12-15", "Dairy", 4000, "Milk and curd")
])

conn.commit()

print("Mess database and sample data created successfully!")

print("\n1. All Students")

cursor.execute("SELECT * FROM students")
for row in cursor.fetchall():
    print(row)


print("\n2. Active Members")

cursor.execute("""
SELECT s.name, m.monthly_fee
FROM students s
JOIN memberships m ON s.student_id = m.student_id
WHERE m.status = 'Active'
""")

for row in cursor.fetchall():
    print(row)


print("\n3. Total Students")

cursor.execute("SELECT COUNT(*) FROM students")
print(cursor.fetchone()[0])


print("\n4. Meal Attendance")

cursor.execute("""
SELECT s.name, m.meal_date, m.meal_type, a.status
FROM attendance a
JOIN students s ON a.student_id = s.student_id
JOIN meals m ON a.meal_id = m.meal_id
""")

for row in cursor.fetchall():
    print(row)


print("\n5. Absent Students")

cursor.execute("""
SELECT s.name, m.meal_date, m.meal_type
FROM attendance a
JOIN students s ON a.student_id = s.student_id
JOIN meals m ON a.meal_id = m.meal_id
WHERE a.status = 'Absent'
""")

for row in cursor.fetchall():
    print(row)


print("\n6. Present Students Per Meal")

cursor.execute("""
SELECT m.meal_date, m.meal_type, COUNT(a.attendance_id)
FROM meals m
LEFT JOIN attendance a
ON m.meal_id = a.meal_id AND a.status = 'Present'
GROUP BY m.meal_id, m.meal_date, m.meal_type
""")

for row in cursor.fetchall():
    print(row)


print("\n7. Total Payment Per Student")

cursor.execute("""
SELECT s.name, COALESCE(SUM(p.amount), 0)
FROM students s
LEFT JOIN payments p ON s.student_id = p.student_id
GROUP BY s.student_id, s.name
""")

for row in cursor.fetchall():
    print(row)


print("\n8. Students With Pending Fees")

cursor.execute("""
SELECT s.name,
       m.monthly_fee - COALESCE(SUM(p.amount), 0) AS pending
FROM students s
JOIN memberships m ON s.student_id = m.student_id
LEFT JOIN payments p
ON s.student_id = p.student_id
AND p.payment_date >= m.start_date
AND (m.end_date IS NULL OR p.payment_date <= m.end_date)
WHERE m.status = 'Active'
GROUP BY s.student_id, s.name, m.membership_id, m.monthly_fee
HAVING pending > 0
""")

for row in cursor.fetchall():
    print(row)


print("\n9. Department-wise Student Count")

cursor.execute("""
SELECT department, COUNT(*)
FROM students
GROUP BY department
""")

for row in cursor.fetchall():
    print(row)


print("\n10. Monthly Collection")

cursor.execute("""
SELECT strftime('%Y-%m', payment_date), SUM(amount)
FROM payments
GROUP BY strftime('%Y-%m', payment_date)
""")

for row in cursor.fetchall():
    print(row)


print("\n11. Total Expenses")

cursor.execute("SELECT SUM(amount) FROM expenses")
print(cursor.fetchone()[0])


print("\n12. Category-wise Expenses")

cursor.execute("""
SELECT category, SUM(amount)
FROM expenses
GROUP BY category
""")

for row in cursor.fetchall():
    print(row)


print("\n13. Daily Menu")

cursor.execute("""
SELECT meal_date, meal_type, food_items
FROM menu
ORDER BY meal_date, meal_type
""")

for row in cursor.fetchall():
    print(row)


print("\n14. Students With No Attendance")

cursor.execute("""
SELECT s.name
FROM students s
LEFT JOIN attendance a
ON s.student_id = a.student_id
WHERE a.attendance_id IS NULL
""")

for row in cursor.fetchall():
    print(row)


print("\n15. Students Absent More Than Once")

cursor.execute("""
SELECT s.name, COUNT(*) AS absent_count
FROM students s
JOIN attendance a ON s.student_id = a.student_id
WHERE a.status = 'Absent'
GROUP BY s.student_id, s.name
HAVING COUNT(*) > 1
""")

for row in cursor.fetchall():
    print(row)

print("\nQUERY OPTIMIZATION")

cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_attendance_student
ON attendance(student_id)
""")

cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_payments_student
ON payments(student_id)
""")

cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_meals_date
ON meals(meal_date)
""")

conn.commit()

print("Three indexes created successfully!")


print("\nOptimized Query 1: Student Attendance")

query1 = """
SELECT student_id, meal_id, status
FROM attendance
WHERE student_id = ?
"""

cursor.execute("EXPLAIN QUERY PLAN " + query1, (1,))
for row in cursor.fetchall():
    print(row)


print("\nOptimized Query 2: Student Payments")

query2 = """
SELECT amount, payment_date
FROM payments
WHERE student_id = ?
"""

cursor.execute("EXPLAIN QUERY PLAN " + query2, (1,))
for row in cursor.fetchall():
    print(row)


print("\nOptimized Query 3: Meals by Date")

query3 = """
SELECT meal_id, meal_type
FROM meals
WHERE meal_date = ?
"""

cursor.execute("EXPLAIN QUERY PLAN " + query3, ("2026-12-20",))
for row in cursor.fetchall():
    print(row)


conn.close()

print("\nMess Management System Completed!")
