
from flask import Flask, render_template, request, jsonify
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)

DATABASE = os.path.join("data", "bills.db")


def get_db():
    os.makedirs("data", exist_ok=True)
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_db()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS bills (
            consumer_number TEXT PRIMARY KEY,
            customer_name TEXT NOT NULL,
            amount REAL NOT NULL,
            billing_month TEXT NOT NULL,
            due_date TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    count = connection.execute(
        "SELECT COUNT(*) FROM bills"
    ).fetchone()[0]

    if count == 0:
        sample_bills = [
            ("1234567890", "Ravi Kumar", 850.00,
             "November 2026", "2026-12-10", "Unpaid"),
            ("9876543210", "Lakshmi Devi", 1250.00,
             "November 2026", "2026-12-12", "Paid"),
            ("4567891230", "Sai Ganesh", 640.00,
             "November 2026", "2026-12-15", "Unpaid")
        ]

        connection.executemany("""
            INSERT INTO bills VALUES (?, ?, ?, ?, ?, ?)
        """, sample_bills)

    connection.commit()
    connection.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/bill/<consumer_number>", methods=["GET"])
def get_bill(consumer_number):
    connection = get_db()

    bill = connection.execute(
        "SELECT * FROM bills WHERE consumer_number = ?",
        (consumer_number,)
    ).fetchone()

    connection.close()

    if bill is None:
        return jsonify({
            "success": False,
            "message": "Consumer number not found"
        }), 404

    return jsonify({
        "success": True,
        "bill": dict(bill),
        "demo": True
    })


@app.route("/api/pay", methods=["POST"])
def simulate_payment():
    data = request.get_json(silent=True) or {}
    consumer_number = data.get("consumer_number", "").strip()

    connection = get_db()

    bill = connection.execute(
        "SELECT * FROM bills WHERE consumer_number = ?",
        (consumer_number,)
    ).fetchone()

    if bill is None:
        connection.close()
        return jsonify({
            "success": False,
            "message": "Bill not found"
        }), 404

    if bill["status"] == "Paid":
        connection.close()
        return jsonify({
            "success": False,
            "message": "This bill is already paid"
        }), 400

    connection.execute("""
        UPDATE bills SET status = 'Paid'
        WHERE consumer_number = ?
    """, (consumer_number,))

    connection.commit()
    connection.close()

    return jsonify({
        "success": True,
        "message": "Demo payment successful",
        "amount": bill["amount"],
        "transaction_id": "DEMO" + datetime.now().strftime("%Y%m%d%H%M%S"),
        "demo": True
    })


@app.route("/api/health")
def health():
    return jsonify({"status": "running"})


if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=5000, debug=False)
