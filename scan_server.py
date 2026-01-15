from flask import Flask, request, jsonify
import sqlite3
import os

app = Flask(__name__)

DATABASE = "school.db"


# ---------- DATABASE HELPER ----------
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# ---------- HEALTH CHECK ----------
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "ok",
        "message": "QR Scan Server is running"
    })


# ---------- SCAN QR CODE ----------
@app.route("/scan", methods=["POST"])
def scan_qr():
    try:
        data = request.get_json()

        if not data:
            return jsonify({"error": "No JSON data received"}), 400

        token = data.get("token")

        if not token:
            return jsonify({"error": "Token is missing"}), 400

        conn = get_db_connection()
        cursor = conn.cursor()

        # ⚠️ CHANGE TABLE NAME IF NEEDED
        cursor.execute(
            "SELECT * FROM qr_tokens WHERE token = ?",
            (token,)
        )

        record = cursor.fetchone()

        if not record:
            conn.close()
            return jsonify({"error": "Invalid QR code"}), 404

        # OPTIONAL: mark token as used
        cursor.execute(
            "UPDATE qr_tokens SET used = 1 WHERE token = ?",
            (token,)
        )
        conn.commit()
        conn.close()

        return jsonify({
            "status": "success",
            "message": "QR code verified",
            "student_id": record["student_id"]
        })

    except Exception as e:
        print("SERVER ERROR:", e)
        return jsonify({"error": "Internal Server Error"}), 500


# ---------- START SERVER ----------
if __name__ == "__main__":
    if not os.path.exists(DATABASE):
        print("❌ Database not found:", DATABASE)

    app.run(host="0.0.0.0", port=5000, debug=True)
