import sqlite3

conn = sqlite3.connect("company_db.db")
cursor = conn.cursor()

print("\n1. Employees Earning More Than Average Salary")

cursor.execute("""
SELECT emp_name, salary
FROM employees
WHERE salary > (
    SELECT AVG(salary)
    FROM employees
)
""")

for row in cursor.fetchall():
    print(row)


print("\n2. Department With Highest Total Salary")

cursor.execute("""
SELECT departments.dept_name, SUM(employees.salary) AS total_salary
FROM employees
INNER JOIN departments
ON employees.dept_id = departments.dept_id
GROUP BY departments.dept_id, departments.dept_name
ORDER BY total_salary DESC
LIMIT 1
""")

for row in cursor.fetchall():
    print(row)

print("\n3. Employee With Second Highest Salary")

cursor.execute("""
SELECT emp_name, salary
FROM employees
WHERE salary = (
    SELECT MAX(salary)
    FROM employees
    WHERE salary < (
        SELECT MAX(salary)
        FROM employees
    )
)
""")

for row in cursor.fetchall():
    print(row)

print("\n4. Employees Working in Same Department as Amit")

cursor.execute("""
SELECT emp_name, dept_id
FROM employees
WHERE dept_id = (
    SELECT dept_id
    FROM employees
    WHERE emp_name = 'Amit'
)
""")

for row in cursor.fetchall():
    print(row)

conn.close()