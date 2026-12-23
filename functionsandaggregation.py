import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

print("\n1. Total Number of Students")

cursor.execute("SELECT COUNT(*) FROM students")
result = cursor.fetchone()

print("Total Students:", result[0])


print("\n2. Average Marks")

cursor.execute("SELECT AVG(marks) FROM students")
result = cursor.fetchone()

print("Average Marks:", result[0])


print("\n3. Highest and Lowest Marks")

cursor.execute("""
SELECT MAX(marks), MIN(marks)
FROM students
""")

result = cursor.fetchone()

print("Highest Marks:", result[0])
print("Lowest Marks:", result[1])


print("\n4. Department-wise Average Marks")

cursor.execute("""
SELECT department, AVG(marks)
FROM students
GROUP BY department
""")

for row in cursor.fetchall():
    print("Department:", row[0], "| Average Marks:", row[1])


print("\n5. Departments with Average Marks > 70")

cursor.execute("""
SELECT department, AVG(marks)
FROM students
GROUP BY department
HAVING AVG(marks) > 70
""")

for row in cursor.fetchall():
    print("Department:", row[0], "| Average Marks:", row[1])

conn.close()
