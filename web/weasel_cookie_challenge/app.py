# app.py
from flask import Flask, request, render_template, make_response, redirect, url_for
import base64, json

app = Flask(__name__)

# Fixed flag used for the challenge validator / admin page
FLAG = "42BCN[WEASEL]{admin_cookie_7f4b}"

# Initial cookie value (Base64 of {"username":"student1","role":"user"})
INITIAL_COOKIE = "eyJ1c2VybmFtZSI6InN0dWRlbnQxIiwicm9sZSI6InVzZXIifQ=="

def decode_profile_cookie(raw):
    try:
        # Accept either raw base64 or url-safe base64 (just in case)
        # Python's b64decode accepts correct padding; add padding if missing
        raw_bytes = raw.encode('utf-8')
        padding = b'=' * (-len(raw_bytes) % 4)
        decoded = base64.b64decode(raw_bytes + padding)
        data = json.loads(decoded.decode('utf-8'))
        return data
    except Exception:
        return None

@app.route("/", methods=["GET", "POST"])
def index():
    # This "login" does not authenticate — it just sets the initial profile cookie.
    if request.method == "POST":
        # Optionally allow username from user, but for simplicity, set the fixed initial cookie
        resp = make_response(redirect(url_for('profile')))
        resp.set_cookie("profile", INITIAL_COOKIE, httponly=False)  # not httpOnly so players can edit
        return resp

    # On GET show a simple page with a "login" and "View profile" button
    resp = make_response(render_template("index.html"))
    # If user visits, also set the cookie automatically to the initial value (common CTF pattern)
    resp.set_cookie("profile", INITIAL_COOKIE, httponly=False)
    return resp

@app.route("/profile")
def profile():
    raw = request.cookies.get("profile")
    if not raw:
        return render_template("profile.html", profile=None, message="No profile cookie found. Visit / and press login or refresh to set the initial cookie.")
    data = decode_profile_cookie(raw)
    if not data:
        return render_template("profile.html", profile=None, message="Could not decode profile cookie.")
    return render_template("profile.html", profile=data, message=None)

@app.route("/admin")
def admin():
    raw = request.cookies.get("profile")
    if not raw:
        return render_template("admin.html", message="No profile cookie found. You are not admin.")
    data = decode_profile_cookie(raw)
    if not data:
        return render_template("admin.html", message="Malformed profile cookie. You are not admin.")
    # WARNING: This is intentionally insecure for the challenge. The server trusts client cookie JSON.
    role = data.get("role")
    if role == "admin":
        return render_template("admin.html", message=None, flag=FLAG)
    else:
        return render_template("admin.html", message="Access denied. Role is not admin.", flag=None)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
