import sqlite3

conn = sqlite3.connect("company_db.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS departments (
    dept_id INT PRIMARY KEY,
    dept_name VARCHAR(50)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    emp_id INT PRIMARY KEY,
    emp_name VARCHAR(50),
    dept_id INT,
    salary INT
)
""")

cursor.execute("SELECT COUNT(*) FROM departments")

if cursor.fetchone()[0] == 0:
    departments = [
        (1, "HR"),
        (2, "IT"),
        (3, "Sales"),
        (4, "Finance")
    ]

    cursor.executemany(
        "INSERT INTO departments VALUES (?, ?)",
        departments
    )

cursor.execute("SELECT COUNT(*) FROM employees")

if cursor.fetchone()[0] == 0:
    employees = [
        (101, "Rahul", 1, 40000),
        (102, "Priya", 2, 60000),
        (103, "Amit", 2, 55000),
        (104, "Neha", 2, 70000),
        (105, "Raj", 3, 45000),
        (106, "Karan", 3, 52000),
        (107, "Meena", None, 35000)
    ]

    cursor.executemany(
        "INSERT INTO employees VALUES (?, ?, ?, ?)",
        employees
    )

conn.commit()

print("\n1. Employee Name with Department Name")

cursor.execute("""
SELECT employees.emp_name, departments.dept_name
FROM employees
INNER JOIN departments
ON employees.dept_id = departments.dept_id
""")

for row in cursor.fetchall():
    print(row)

print("\n2. Employees Earning More Than 50000")

cursor.execute("""
SELECT emp_name, salary
FROM employees
WHERE salary > 50000
""")

for row in cursor.fetchall():
    print(row)


print("\n3. Department-wise Total Salary")

cursor.execute("""
SELECT departments.dept_name, SUM(employees.salary)
FROM employees
INNER JOIN departments
ON employees.dept_id = departments.dept_id
GROUP BY departments.dept_id, departments.dept_name
""")

for row in cursor.fetchall():
    print(row)

print("\n4. Departments with More Than 2 Employees")

cursor.execute("""
SELECT departments.dept_name, COUNT(employees.emp_id)
FROM departments
INNER JOIN employees
ON departments.dept_id = employees.dept_id
GROUP BY departments.dept_id, departments.dept_name
HAVING COUNT(employees.emp_id) > 2
""")

for row in cursor.fetchall():
    print(row)

print("\n5. Employees Without a Department")

cursor.execute("""
SELECT emp_name
FROM employees
WHERE dept_id IS NULL
""")

for row in cursor.fetchall():
    print(row)


conn.close()
