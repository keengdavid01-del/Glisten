import sqlite3

conn = sqlite3.connect("school.db")
cursor = conn.cursor()

# Insert test students
cursor.execute(
    "INSERT INTO students (name, class) VALUES (?, ?)",
    ("John Okafor", "SS2 Science")
)

cursor.execute(
    "INSERT INTO students (name, class) VALUES (?, ?)",
    ("Mary Bello", "SS3 Arts")
)

# Insert test parents (linked to students)
cursor.execute(
    "INSERT INTO parents (name, qr_token, student_id) VALUES (?, ?, ?)",
    ("Mr. Okafor", "token_john_001", 1)
)

cursor.execute(
    "INSERT INTO parents (name, qr_token, student_id) VALUES (?, ?, ?)",
    ("Mrs. Bello", "token_mary_001", 2)
)

conn.commit()
conn.close()

print("✅ Test data inserted successfully")
