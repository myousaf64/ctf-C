from flask import Flask, request, redirect, url_for, render_template, session
import sqlite3, os

app = Flask(__name__)
app.secret_key = "weasel_ctf_dev_secret_key"  # static on purpose for CTF

DB_PATH = os.path.join(os.getcwd(), "data", "users.db")

def get_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def index():
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html", error=None)

    username = request.form.get("username", "")
    password = request.form.get("password", "")

    # INTENTIONAL SQL INJECTION VULNERABILITY (do NOT fix for this challenge)
    query = "SELECT * FROM users WHERE username = '{}' AND password = '{}'".format(username, password)

    db = get_db()
    cur = db.cursor()
    try:
        cur.execute(query)
        rows = cur.fetchall()
    except Exception as e:
        return render_template("login.html", error=f"Query error: {e}")

    if rows:
        session["user"] = rows[0]["username"]
        # mark admin if ANY returned row is admin (tautology should include admin)
        session["is_admin"] = any(r["username"] == "admin" for r in rows)
        return redirect(url_for("dashboard"))

    return render_template("login.html", error="Invalid credentials")

@app.route("/dashboard")
def dashboard():
    user = session.get("user")
    if not user:
        return redirect(url_for("login"))
    flag = "42BCN{sql_bypass_f9}" if session.get("is_admin") else None
    return render_template("dashboard.html", user=user, flag=flag)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    # app runs on 5002 to avoid clashing with other modules
    app.run(host="0.0.0.0", port=5002, debug=False)
