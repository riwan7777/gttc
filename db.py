import sqlite3

DB_NAME = "fees.db"


def create_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS fees (   id INTEGER PRIMARY KEY AUTOINCREMENT, student_name TEXT,
    class_name TEXT, fee_month TEXT,fee_amount INTEGER,  payment_mode TEXT,  receipt_no TEXT  )""")
    conn.commit()
    conn.close()


def insert_fee(student_name, class_name, fee_month, fee_amount, payment_mode, receipt_no):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO fees (student_name, class_name, fee_month, fee_amount, payment_mode, receipt_no)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (student_name, class_name, fee_month, fee_amount, payment_mode, receipt_no))
    conn.commit()
    conn.close()


def fetch_all_fees():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT * FROM fees")
    all_records = cur.fetchall()
    conn.close()
    return all_records


create_db()
