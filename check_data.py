import sqlite3

conn = sqlite3.connect("school.db")
cursor = conn.cursor()

cursor.execute("""
SELECT parents.name, students.name, students.class, parents.qr_token
FROM parents
JOIN students ON parents.student_id = students.id
""")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()
