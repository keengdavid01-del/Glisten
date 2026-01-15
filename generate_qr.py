import sqlite3
import qrcode
import os

# Folder to store QR codes
QR_FOLDER = "qr_codes"
os.makedirs(QR_FOLDER, exist_ok=True)

# Change this IP to your PA computer's local IP later
BASE_URL = "http://127.0.0.1:5000/scan"

conn = sqlite3.connect("school.db")
cursor = conn.cursor()

cursor.execute("SELECT name, qr_token FROM parents")
parents = cursor.fetchall()

for parent_name, token in parents:
    qr_url = f"{BASE_URL}/{token}"

    img = qrcode.make(qr_url)
    filename = f"{QR_FOLDER}/{parent_name.replace(' ', '_')}.png"
    img.save(filename)

    print(f"QR generated for {parent_name}: {qr_url}")

conn.close()
