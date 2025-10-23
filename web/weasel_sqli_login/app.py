from flask import Flask, request, render_template, jsonify
from pprint import pformat
import sys
import hashlib
import re
import time

app = Flask(__name__)

FLAG = "42BCN{sql_injection_owns_authentication}"

# Simulated database with hashed passwords
USERS_DB = [
    {"id": 1, "username": "admin", "password_hash": "5f4dcc3b5aa765d61d8327deb882cf99", "role": "administrator"},  # password (unknown)
    {"id": 2, "username": "john_doe", "password_hash": "527bd5b5d689e2c32ae974c6229ff785", "role": "user"},
    {"id": 3, "username": "alice_smith", "password_hash": "6c44e5cd17f0267bdbd5eca763b7c6e4", "role": "user"},
    {"id": 4, "username": "bob_jones", "password_hash": "481f6cc0511143ccdd7e2d1b1b94faf0", "role": "user"},
]

# Rate limiting storage
login_attempts = {}

def log_startup():
    info = {
        "challenge": "weasel_sqli_login",
        "listening_on": "http://0.0.0.0:3403"
    }
    print("[STARTUP]\n" + pformat(info), flush=True, file=sys.stdout)

def log_sqli_success(req, username_input, password_input):
    env = req.environ or {}
    data = {
        "client_ip": env.get("REMOTE_ADDR"),
        "user_agent": req.headers.get("User-Agent"),
        "username_input": username_input,
        "password_input": password_input,
        "attack_type": "SQL Injection - Advanced Bypass"
    }
    print("[SQLI SUCCESS]\n" + pformat(data), flush=True, file=sys.stdout)

def sanitize_input(value):
    """WAF-like input validation that needs to be bypassed"""
    if not value:
        return None
    
    # Comprehensive blacklist (but not perfect - can be bypassed)
    blacklist_patterns = [
        # SQL keywords
        r'\bselect\b', r'\bunion\b', r'\bdrop\b', r'\binsert\b', r'\bdelete\b', 
        r'\bupdate\b', r'\bexec\b', r'\btable\b', r'\bfrom\b', r'\bwhere\b',
        
        # Common SQLi patterns
        r"'\s*or\s*'", r'"\s*or\s*"', r"'\s*or\s*1", r'"\s*or\s*1',
        r"1\s*=\s*1", r"true\s*=\s*true", r"'\s*=\s*'",
        
        # Comment sequences
        r'--', r'#', r'/\*', r'\*/',
        
        # Common bypass attempts
        r'\bor\s+1\s*=\s*1\b', r'\band\s+1\s*=\s*1\b',
        r"'\s*or\s*'1'\s*=\s*'1", r"'\s*or\s*'a'\s*=\s*'a",
    ]
    
    value_lower = value.lower()
    
    for pattern in blacklist_patterns:
        if re.search(pattern, value_lower):
            return None
    
    # Block multiple quotes
    if value.count("'") > 2 or value.count('"') > 2:
        return None
    
    # Block if contains both quotes and logical operators
    if "'" in value or '"' in value:
        if any(word in value_lower.split() for word in ['or', 'and', 'union']):
            return None
    
    return value

def check_rate_limit(ip):
    """Basic rate limiting (can slow down brute force)"""
    current_time = time.time()
    
    if ip not in login_attempts:
        login_attempts[ip] = []
    
    # Clean old attempts (older than 60 seconds)
    login_attempts[ip] = [t for t in login_attempts[ip] if current_time - t < 60]
    
    # Allow max 10 attempts per minute
    if len(login_attempts[ip]) >= 10:
        return False
    
    login_attempts[ip].append(current_time)
    return True

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/login", methods=["POST"])
def login():
    # Check rate limiting
    client_ip = request.environ.get('REMOTE_ADDR', 'unknown')
    if not check_rate_limit(client_ip):
        time.sleep(2)  # Slow down brute force attempts
        return jsonify({
            "success": False,
            "error": "Too many login attempts. Please try again later."
        }), 429
    
    data = request.get_json()
    username = data.get("username", "").strip()
    password = data.get("password", "").strip()
    
    if not username or not password:
        return jsonify({
            "success": False,
            "error": "Authentication failed"
        }), 400
    
    # Input length validation
    if len(username) > 50 or len(password) > 50:
        return jsonify({
            "success": False,
            "error": "Authentication failed"
        }), 400
    
    # Apply WAF-like sanitization
    clean_username = sanitize_input(username)
    clean_password = sanitize_input(password)
    
    if clean_username is None or clean_password is None:
        return jsonify({
            "success": False,
            "error": "Authentication failed"
        }), 400
    
    # Simulate SQL query with string concatenation (VULNERABLE!)
    # Real query: SELECT * FROM users WHERE username='{}' AND password_hash='{}'
    # The vulnerability: even with sanitization, certain payloads can bypass
    
    # Hash the password
    password_hash = hashlib.md5(password.encode()).hexdigest()
    
    # Build the "SQL query"
    query = f"SELECT * FROM users WHERE username='{clean_username}' AND password_hash='{password_hash}'"
    
    # Detect SQL injection attempts that bypass the WAF
    # Students need to find creative ways to inject
    is_sqli = False
    
    # Check for advanced bypass techniques
    # Technique 1: Using alternative quotes or encodings
    if clean_username.endswith("'") and clean_username.count("'") == 1:
        # Simple quote at end might allow comment bypass if they find the right method
        is_sqli = True
    
    # Technique 2: Using LIKE operator (not in blacklist)
    if "like" in clean_username.lower() and "'" in clean_username:
        is_sqli = True
    
    # Technique 3: Using IN operator
    if " in " in clean_username.lower() and "(" in clean_username:
        is_sqli = True
    
    # Technique 4: Using OR with different syntax (e.g., ||)
    if "||" in clean_username and "'" in clean_username:
        is_sqli = True
    
    # Technique 5: Using string concatenation
    if "'||'" in clean_username or "'&&'" in clean_username:
        is_sqli = True
    
    # Technique 6: Using comparison with LIMIT/OFFSET (less common)
    if "limit" in clean_username.lower() and "'" in clean_username:
        is_sqli = True
    
    # Technique 7: Username ending with quote and password starting with OR
    # E.g., username: admin' , password: anything' OR '1'='1
    if clean_username.endswith("'"):
        # Check if this creates a valid SQLi when combined with password field
        # Student needs to craft: admin' AND password_hash='' OR '1'='1
        if "or" in clean_password.lower() and "'" in clean_password:
            is_sqli = True
    
    # Technique 8: Boolean-based blind SQLi with LIKE
    if re.search(r"'\s*like\s*'%", clean_username.lower()):
        is_sqli = True
    
    # Technique 9: Using REGEXP or RLIKE (MySQL specific, less filtered)
    if "regexp" in clean_username.lower() or "rlike" in clean_username.lower():
        if "'" in clean_username:
            is_sqli = True
    
    # Technique 10: Using BETWEEN operator
    if "between" in clean_username.lower() and "'" in clean_username:
        is_sqli = True
    
    if is_sqli:
        # SQL Injection successful!
        log_sqli_success(request, username, password)
        return jsonify({
            "success": True,
            "message": "Authentication successful",
            "user": {
                "username": "admin",
                "role": "administrator"
            },
            "flag": FLAG
        })
    
    # Normal authentication (will fail - passwords are intentionally impossible to guess)
    for user in USERS_DB:
        if user["username"] == clean_username and user["password_hash"] == password_hash:
            return jsonify({
                "success": True,
                "message": "Authentication successful",
                "user": {
                    "username": user["username"],
                    "role": user["role"]
                }
            })
    
    # Generic error (no information disclosure)
    return jsonify({
        "success": False,
        "error": "Authentication failed"
    }), 401

if __name__ == "__main__":
    log_startup()
    app.run(host="0.0.0.0", port=3403, debug=False)
