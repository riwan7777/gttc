from flask import Flask, request, render_template, redirect, url_for
import sqlite3
import db

app = Flask(__name__)


@app.route("/")
def home():
    message = request.args.get("msg")
    return render_template("fee_form.html", message=message)


@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("student_name")
    class_name = request.form.get("class_name")
    month = request.form.get("fee_month")
    amount = request.form.get("fee_amount")
    payment = request.form.get("payment_mode")
    receipt = request.form.get("receipt_no")

    db.insert_fee(name, class_name, month, amount, payment, receipt)

    return redirect(url_for("home", msg="✅ Fee record saved successfully!"))


@app.route("/delete/<int:record_id>")
def delete(record_id):
    conn = sqlite3.connect("fees.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM fees WHERE id = ?", (record_id,))
    conn.commit()
    conn.close()
    return redirect(url_for("records"))


@app.route("/records")
def records():
    all_records = db.fetch_all_fees()
    return render_template("records.html", records=all_records)


@app.route("/edit/<int:record_id>")
def edit(record_id):
    conn = sqlite3.connect("fees.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM fees WHERE id = ?", (record_id,))
    record = cur.fetchone()
    conn.close()
    return render_template("edit.html", r=record)


@app.route("/update_records/<int:record_id>", methods=["POST"])
def update(record_id):
    name = request.form.get("student_name")
    class_name = request.form.get("class_name")
    month = request.form.get("fee_month")
    amount = request.form.get("fee_amount")
    payment = request.form.get("payment_mode")
    receipt = request.form.get("receipt_no")
    conn = sqlite3.connect("fees.db")
    cur = conn.cursor()
    conn.execute("UPDATE fees SET student_name=?,class_name=?,fee_month=?,fee_amount=?,payment_mode=?,receipt_no=? "
                 "WHERE id=?", (name, class_name, month, amount, payment, receipt, record_id,))
    conn.commit()
    conn.close()
    return redirect(url_for("records"))


if __name__ == "__main__":
    app.run(debug=True)
