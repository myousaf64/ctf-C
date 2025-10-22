from flask import Flask, request, render_template, jsonify
from pprint import pformat
import sys

app = Flask(__name__)

FLAG = "42BCN{sql_injection_owns_authentication}"

# Simulated database
USERS_DB = [
    {"id": 1, "username": "admin", "password": "P@ssw0rd!2024", "role": "administrator"},
    {"id": 2, "username": "john", "password": "john123", "role": "user"},
    {"id": 3, "username": "alice", "password": "alice456", "role": "user"},
    {"id": 4, "username": "bob", "password": "bob789", "role": "user"},
]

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
        "attack_type": "SQL Injection"
    }
    print("[SQLI SUCCESS]\n" + pformat(data), flush=True, file=sys.stdout)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    username = data.get("username", "").strip()
    password = data.get("password", "").strip()
    
    if not username or not password:
        return jsonify({
            "success": False,
            "error": "Username and password required"
        }), 400
    
    # Simulated vulnerable SQL query construction
    # In reality this would be: SELECT * FROM users WHERE username='{}' AND password='{}'
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    
    # Check for SQL injection patterns
    sqli_patterns = [
        "' OR '1'='1",
        "' OR 1=1",
        "' OR '1'='1'--",
        "' OR 1=1--",
        "admin'--",
        "admin'#",
        "' OR 'a'='a",
        "') OR ('1'='1",
        "' OR ''='",
        "1' OR '1'='1",
    ]
    
    # Check if either field contains SQLi
    username_lower = username.lower()
    password_lower = password.lower()
    
    is_sqli = False
    for pattern in sqli_patterns:
        if pattern.lower() in username_lower or pattern.lower() in password_lower:
            is_sqli = True
            break
    
    # Also check for basic SQLi characters
    if ("'" in username or "'" in password) and ("or" in username_lower or "or" in password_lower):
        is_sqli = True
    
    if is_sqli:
        # SQL Injection successful!
        log_sqli_success(request, username, password)
        return jsonify({
            "success": True,
            "message": "Authentication bypassed via SQL Injection!",
            "user": {
                "username": "admin",
                "role": "administrator"
            },
            "flag": FLAG,
            "vulnerable_query": query,
            "explanation": "The SQL injection manipulated the query to always return true, bypassing authentication."
        })
    
    # Normal authentication check
    for user in USERS_DB:
        if user["username"] == username and user["password"] == password:
            return jsonify({
                "success": True,
                "message": "Login successful with valid credentials",
                "user": {
                    "username": user["username"],
                    "role": user["role"]
                },
                "note": "You logged in legitimately, but the goal is to use SQL injection to bypass authentication!"
            })
    
    # Authentication failed
    return jsonify({
        "success": False,
        "error": "Invalid username or password",
        "hint": "The login form is vulnerable to SQL injection. Try manipulating the SQL query..."
    })

@app.route("/hint")
def hint():
    return jsonify({
        "vulnerability": "SQL Injection in login form",
        "query_structure": "SELECT * FROM users WHERE username='[INPUT]' AND password='[INPUT]'",
        "goal": "Make the WHERE clause always evaluate to true",
        "example_payloads": [
            "' OR '1'='1",
            "' OR 1=1--",
            "admin'--",
            "' OR 'a'='a"
        ],
        "hint": "Try entering a SQLi payload in the username field and any password"
    })

if __name__ == "__main__":
    log_startup()
    app.run(host="0.0.0.0", port=3403, debug=False)
