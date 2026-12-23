
import sqlite3

conn = sqlite3.connect("company_db.db")
cursor = conn.cursor()

# Create employees table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employee_details (
    emp_id INTEGER PRIMARY KEY,
    emp_name TEXT,
    salary INTEGER,
    department TEXT,
    hire_date TEXT
)
""")

cursor.execute("SELECT COUNT(*) FROM employee_details")

if cursor.fetchone()[0] == 0:
    employees = [
        (1, "Rahul", 50000, "IT", "2026-10-10"),
        (2, "Priya", 70000, "HR", "2026-11-15"),
        (3, "Amit", 60000, "IT", "2026-08-20"),
        (4, "Neha", 70000, "Finance", "2026-12-01"),
        (5, "Raj", 40000, "HR", "2026-05-10"),
        (6, "Karan", 50000, "IT", "2026-09-15")
    ]

    cursor.executemany("""
    INSERT INTO employee_details
    VALUES (?, ?, ?, ?, ?)
    """, employees)

conn.commit()


print("\n1. Nth Highest Salary")

n = 2

cursor.execute("""
SELECT DISTINCT salary
FROM employee_details
ORDER BY salary DESC
LIMIT 1 OFFSET ?
""", (n - 1,))

result = cursor.fetchone()

if result:
    print(n, "Highest Salary:", result[0])
else:
    print("Salary not found")


print("\n2. Remove Duplicate Records")

cursor.execute("""
DELETE FROM employee_details
WHERE emp_id NOT IN (
    SELECT MIN(emp_id)
    FROM employee_details
    GROUP BY emp_name, salary, department, hire_date
)
""")

conn.commit()

print("Duplicate records removed successfully!")


cursor.execute("""
CREATE TABLE IF NOT EXISTS employee_backup (
    emp_id INTEGER,
    emp_name TEXT,
    salary INTEGER
)
""")

cursor.execute("SELECT COUNT(*) FROM employee_backup")

if cursor.fetchone()[0] == 0:
    cursor.executemany("""
    INSERT INTO employee_backup VALUES (?, ?, ?)
    """, [
        (1, "Rahul", 50000),
        (2, "Priya", 70000),
        (7, "Vishal", 45000)
    ])

conn.commit()

print("\n3. Common Records in Two Tables")

cursor.execute("""
SELECT emp_id, emp_name, salary
FROM employee_details

INTERSECT

SELECT emp_id, emp_name, salary
FROM employee_backup
""")

for row in cursor.fetchall():
    print(row)


print("\n4. Employees Hired in Last 6 Months")

cursor.execute("""
SELECT emp_name, hire_date
FROM employee_details
WHERE hire_date >= date('now', '-6 months')
AND hire_date <= date('now')
""")

for row in cursor.fetchall():
    print(row)


print("\n5. Find Continuous Duplicate Values")

cursor.execute("""
CREATE TABLE IF NOT EXISTS logs (
    id INTEGER PRIMARY KEY,
    value TEXT
)
""")

cursor.execute("SELECT COUNT(*) FROM logs")

if cursor.fetchone()[0] == 0:
    cursor.executemany("""
    INSERT INTO logs (id, value) VALUES (?, ?)
    """, [
        (1, "A"),
        (2, "A"),
        (3, "B"),
        (4, "B"),
        (5, "B"),
        (6, "C"),
        (7, "A")
    ])

conn.commit()

cursor.execute("""
SELECT value, COUNT(*) AS consecutive_count
FROM (
    SELECT value,
           id - ROW_NUMBER() OVER (
               PARTITION BY value
               ORDER BY id
           ) AS grp
    FROM logs
)
GROUP BY value, grp
HAVING COUNT(*) > 1
ORDER BY MIN(grp)
""")

for row in cursor.fetchall():
    print(row)


conn.close()

print("\nAll SQL Operations Completed!")
