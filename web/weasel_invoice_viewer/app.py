from flask import Flask, request, render_template, jsonify, session, redirect, url_for
from pprint import pformat
import sys

app = Flask(__name__)
app.secret_key = "insecure_secret_key_2024"

FLAG = "42BCN{broken_access_control_exposes_data}"

# Simulated database of users and invoices
USERS = {
    "user1": {"id": 1, "username": "john_doe", "email": "john@example.com", "password": "password123"},
    "user2": {"id": 2, "username": "jane_smith", "email": "jane@example.com", "password": "password456"},
    "admin": {"id": 3, "username": "admin", "email": "admin@example.com", "password": "admin2024"},
}

INVOICES = {
    1: {"id": 1, "user_id": 1, "amount": "$125.50", "date": "2025-10-15", "description": "Web Hosting - October", "status": "Paid"},
    2: {"id": 2, "user_id": 1, "amount": "$45.00", "date": "2025-10-10", "description": "Domain Registration", "status": "Paid"},
    3: {"id": 3, "user_id": 2, "amount": "$299.99", "date": "2025-10-12", "description": "Premium Support Plan", "status": "Pending"},
    4: {"id": 4, "user_id": 2, "amount": "$89.99", "date": "2025-10-08", "description": "SSL Certificate", "status": "Paid"},
    5: {"id": 5, "user_id": 3, "amount": "$999.99", "date": "2025-10-20", "description": "Enterprise License", "status": "Paid", "flag": FLAG},
}

def log_startup():
    info = {
        "challenge": "weasel_invoice_viewer",
        "listening_on": "http://0.0.0.0:3404"
    }
    print("[STARTUP]\n" + pformat(info), flush=True, file=sys.stdout)

def log_idor_exploit(req, invoice_id, user_id):
    env = req.environ or {}
    data = {
        "client_ip": env.get("REMOTE_ADDR"),
        "user_agent": req.headers.get("User-Agent"),
        "accessed_invoice": invoice_id,
        "logged_in_user": user_id,
        "vulnerability": "IDOR"
    }
    print("[IDOR EXPLOIT]\n" + pformat(data), flush=True, file=sys.stdout)

@app.route("/")
def index():
    if "user_id" not in session:
        return redirect(url_for("login"))
    return render_template("index.html", user=get_user_by_id(session["user_id"]))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        data = request.get_json()
        username = data.get("username", "").strip()
        password = data.get("password", "").strip()
        
        for user_key, user_data in USERS.items():
            if user_data["username"] == username and user_data["password"] == password:
                session["user_id"] = user_data["id"]
                session["username"] = user_data["username"]
                return jsonify({"success": True, "redirect": "/"})
        
        return jsonify({"success": False, "error": "Invalid credentials"}), 401
    
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/api/invoices")
def list_invoices():
    if "user_id" not in session:
        return jsonify({"error": "Not authenticated"}), 401
    
    user_id = session["user_id"]
    user_invoices = [inv for inv in INVOICES.values() if inv["user_id"] == user_id]
    
    return jsonify({"invoices": user_invoices})

@app.route("/invoice/<int:invoice_id>")
def view_invoice(invoice_id):
    if "user_id" not in session:
        return redirect(url_for("login"))
    
    invoice = INVOICES.get(invoice_id)
    
    if not invoice:
        return "Invoice not found", 404
    
    # VULNERABILITY: No authorization check!
    # Should verify: invoice["user_id"] == session["user_id"]
    
    # Log if user accessed someone else's invoice
    if invoice["user_id"] != session["user_id"]:
        log_idor_exploit(request, invoice_id, session["user_id"])
    
    return render_template("invoice.html", invoice=invoice, user=get_user_by_id(session["user_id"]))

def get_user_by_id(user_id):
    for user in USERS.values():
        if user["id"] == user_id:
            return user
    return None

if __name__ == "__main__":
    log_startup()
    app.run(host="0.0.0.0", port=3404, debug=False)
