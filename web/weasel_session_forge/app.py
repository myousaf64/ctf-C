from flask import Flask, request, render_template, make_response, redirect, url_for
from pprint import pformat
import sys
import pickle
import base64
import hashlib

app = Flask(__name__)

FLAG = "42BCN{pickle_deserialization_grants_power}"

def log_startup():
    info = {
        "challenge": "weasel_session_forge",
        "listening_on": "http://0.0.0.0:3405"
    }
    print("[STARTUP]\n" + pformat(info), flush=True, file=sys.stdout)

def log_exploit(req, session_data):
    env = req.environ or {}
    data = {
        "client_ip": env.get("REMOTE_ADDR"),
        "user_agent": req.headers.get("User-Agent"),
        "forged_session": session_data,
        "vulnerability": "Insecure Deserialization"
    }
    print("[DESERIALIZATION EXPLOIT]\n" + pformat(data), flush=True, file=sys.stdout)

class UserSession:
    def __init__(self, username, role="user"):
        self.username = username
        self.role = role
        self.authenticated = True

def serialize_session(user_session):
    """Serialize session object using pickle (UNSAFE!)"""
    pickled = pickle.dumps(user_session)
    encoded = base64.b64encode(pickled).decode('utf-8')
    return encoded

def deserialize_session(session_cookie):
    """Deserialize session from cookie (VULNERABLE!)"""
    try:
        decoded = base64.b64decode(session_cookie)
        user_session = pickle.loads(decoded)  # DANGER!
        return user_session
    except:
        return None

@app.route("/")
def index():
    session_cookie = request.cookies.get("session")
    
    if session_cookie:
        user_session = deserialize_session(session_cookie)
        if user_session and user_session.authenticated:
            return render_template("dashboard.html", user=user_session)
    
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        
        # Simple authentication (guest/guest)
        if username == "guest" and password == "guest123":
            user_session = UserSession(username="guest", role="user")
            session_data = serialize_session(user_session)
            
            response = make_response(redirect(url_for("index")))
            response.set_cookie("session", session_data, httponly=True)
            return response
        
        return render_template("login.html", error="Invalid credentials")
    
    return render_template("login.html")

@app.route("/logout")
def logout():
    response = make_response(redirect(url_for("login")))
    response.set_cookie("session", "", expires=0)
    return response

@app.route("/admin")
def admin():
    session_cookie = request.cookies.get("session")
    
    if not session_cookie:
        return "Not authenticated", 401
    
    user_session = deserialize_session(session_cookie)
    
    if not user_session or not user_session.authenticated:
        return "Not authenticated", 401
    
    if user_session.role != "admin":
        return "Access denied - Admin only", 403
    
    # Admin accessed!
    log_exploit(request, {
        "username": user_session.username,
        "role": user_session.role
    })
    
    return render_template("admin.html", flag=FLAG, user=user_session)

@app.route("/debug")
def debug():
    """Debug endpoint to show session structure"""
    session_cookie = request.cookies.get("session")
    
    if not session_cookie:
        return render_template("debug.html", session_data=None)
    
    user_session = deserialize_session(session_cookie)
    
    debug_info = {
        "cookie_value": session_cookie[:50] + "...",
        "username": user_session.username if user_session else None,
        "role": user_session.role if user_session else None,
        "authenticated": user_session.authenticated if user_session else None
    }
    
    return render_template("debug.html", session_data=debug_info)

if __name__ == "__main__":
    log_startup()
    app.run(host="0.0.0.0", port=3405, debug=False)
