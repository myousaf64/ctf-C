from flask import Flask, request, render_template, redirect, url_for, session, make_response
from pprint import pformat
import sys
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)

FLAG = "42BCN{csrf_tricks_users_into_actions}"

# Simple user database
users = {
    "admin": {"password": "admin123", "email": "admin@example.com", "role": "admin"},
    "victim": {"password": "victim123", "email": "victim@example.com", "role": "user"}
}

def log_startup():
    info = {
        "challenge": "weasel_admin_action",
        "listening_on": "http://0.0.0.0:3406"
    }
    print("[STARTUP]\n" + pformat(info), flush=True, file=sys.stdout)

def log_exploit(req, action_data):
    env = req.environ or {}
    data = {
        "client_ip": env.get("REMOTE_ADDR"),
        "user_agent": req.headers.get("User-Agent"),
        "referer": req.headers.get("Referer"),
        "action": action_data,
        "vulnerability": "CSRF"
    }
    print("[CSRF EXPLOIT]\n" + pformat(data), flush=True, file=sys.stdout)

@app.route("/")
def index():
    if "username" not in session:
        return redirect(url_for("login"))
    return redirect(url_for("dashboard"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        
        if username in users and users[username]["password"] == password:
            session["username"] = username
            session["role"] = users[username]["role"]
            return redirect(url_for("dashboard"))
        
        return render_template("login.html", error="Invalid credentials")
    
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/dashboard")
def dashboard():
    if "username" not in session:
        return redirect(url_for("login"))
    
    user = {
        "username": session["username"],
        "email": users[session["username"]]["email"],
        "role": session["role"]
    }
    
    return render_template("dashboard.html", user=user)

@app.route("/change-email", methods=["POST"])
def change_email():
    """VULNERABLE: No CSRF protection!"""
    if "username" not in session:
        return "Not authenticated", 401
    
    new_email = request.form.get("email", "").strip()
    
    if not new_email:
        return "Email required", 400
    
    # Change user's email (NO CSRF TOKEN CHECK!)
    username = session["username"]
    old_email = users[username]["email"]
    users[username]["email"] = new_email
    
    # If admin's email was changed, show flag
    if username == "admin" and new_email != old_email:
        log_exploit(request, {
            "username": username,
            "old_email": old_email,
            "new_email": new_email
        })
        return render_template("success.html", flag=FLAG, new_email=new_email)
    
    return redirect(url_for("profile"))

@app.route("/profile")
def profile():
    if "username" not in session:
        return redirect(url_for("login"))
    
    user = {
        "username": session["username"],
        "email": users[session["username"]]["email"],
        "role": session["role"]
    }
    
    return render_template("profile.html", user=user)

if __name__ == "__main__":
    log_startup()
    app.run(host="0.0.0.0", port=3406, debug=False)
