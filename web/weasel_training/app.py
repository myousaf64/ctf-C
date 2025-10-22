from flask import Flask, request, render_template, jsonify, Response, session
from datetime import datetime
import secrets
import sys
import os
from pprint import pformat

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)

FLAG_EX00 = "42BCN{directory_listing_is_dangerous}"
FLAG_EX01 = "42BCN{fuzzing_reveals_hidden_paths}"
FLAG_EX02 = "42BCN{path_traversal_breaks_barriers}"
FLAG_EX03 = "42BCN{sql_injection_bypasses_auth}"

HIDDEN_DIR = "secret_backup"

def log_startup():
    info = {
        "challenge": "weasel_training",
        "missions": ["ex00_directory", "ex01_fuzzing", "ex02_traversal", "ex03_sqli"],
        "listening_on": "http://0.0.0.0:3317"
    }
    print("[STARTUP]\n" + pformat(info), flush=True, file=sys.stdout)

def log_solve(exercise, req):
    env = req.environ or {}
    data = {
        "exercise": exercise,
        "client_ip": env.get("REMOTE_ADDR"),
        "user_agent": req.headers.get("User-Agent"),
        "timestamp": datetime.now().isoformat()
    }
    print(f"[SOLVE - {exercise}]\n" + pformat(data), flush=True, file=sys.stdout)

@app.route("/")
def index():
    return render_template("index.html")

# =============================================================================
# EX00 - Directory Listing Misconfiguration
# =============================================================================

@app.route("/ex00")
def ex00_directory():
    return render_template("ex00_directory.html")

@app.route("/ex00/files")
def ex00_files():
    """Simulated file server with directory listing enabled"""
    files = [
        {"name": "index.html", "type": "file", "size": "2.3 KB"},
        {"name": "about.html", "type": "file", "size": "1.8 KB"},
        {"name": "images", "type": "directory", "size": "-"},
        {"name": "css", "type": "directory", "size": "-"},
        {"name": "backup", "type": "directory", "size": "-"},
    ]
    return jsonify({"path": "/", "files": files})

@app.route("/ex00/files/backup")
def ex00_backup():
    """The backup directory containing the flag"""
    files = [
        {"name": "config.old", "type": "file", "size": "512 B"},
        {"name": "database.sql.bak", "type": "file", "size": "45 KB"},
        {"name": "flag.txt", "type": "file", "size": "48 B"},
    ]
    return jsonify({"path": "/backup", "files": files})

@app.route("/ex00/files/backup/flag.txt")
def ex00_flag():
    """Retrieve the flag from backup directory"""
    log_solve("ex00", request)
    return Response(FLAG_EX00, mimetype="text/plain")

# =============================================================================
# EX01 - Directory Fuzzing / Route Enumeration
# =============================================================================

@app.route("/ex01")
def ex01_fuzzing():
    return render_template("ex01_fuzzing.html")

COMMON_DIRS = [
    "admin", "backup", "test", "dev", "api", "config", 
    "uploads", "images", "css", "js", "login", "dashboard",
    "private", "secret", "hidden", "temp", "old"
]

@app.route("/ex01/fuzz", methods=["POST"])
def ex01_fuzz():
    """Endpoint to fuzz for hidden directories"""
    data = request.get_json()
    word = data.get("word", "").strip()
    
    if word == HIDDEN_DIR:
        return jsonify({"status": "found", "code": 200, "message": "Directory exists!"})
    elif word in COMMON_DIRS:
        return jsonify({"status": "not_found", "code": 404, "message": "Not Found"})
    else:
        return jsonify({"status": "not_found", "code": 404, "message": "Not Found"})

@app.route("/ex01/secret_backup")
def ex01_secret():
    """The hidden directory that must be found through fuzzing"""
    return jsonify({
        "message": "You found the hidden directory!",
        "files": ["notes.txt", "credentials.old", "flag.txt"]
    })

@app.route("/ex01/secret_backup/flag.txt")
def ex01_flag():
    """Get the flag from the hidden directory"""
    log_solve("ex01", request)
    return Response(FLAG_EX01, mimetype="text/plain")

# =============================================================================
# EX02 - Path Traversal
# =============================================================================

@app.route("/ex02")
def ex02_traversal():
    return render_template("ex02_traversal.html")

PUBLIC_FILES = {
    "welcome.txt": "Welcome to our file viewer!",
    "info.txt": "This is a demo file viewer application.",
    "readme.txt": "Read me first: Always validate user input!",
}

@app.route("/ex02/view", methods=["POST"])
def ex02_view():
    """File viewer vulnerable to path traversal"""
    data = request.get_json()
    filename = data.get("filename", "").strip()
    
    # Check for public files first
    if filename in PUBLIC_FILES:
        return jsonify({
            "success": True,
            "filename": filename,
            "content": PUBLIC_FILES[filename]
        })
    
    # Check for path traversal attempts
    if "../" in filename or "..\\" in filename:
        # Simulated path traversal to sensitive file
        if "flag" in filename.lower():
            log_solve("ex02", request)
            return jsonify({
                "success": True,
                "filename": filename,
                "content": f"[SENSITIVE FILE]\n{FLAG_EX02}\n\nThis file should not be accessible!"
            })
        else:
            return jsonify({
                "success": True,
                "filename": filename,
                "content": "[SYSTEM FILE]\nPermission denied or file not found."
            })
    
    return jsonify({
        "success": False,
        "error": "File not found. Available files: welcome.txt, info.txt, readme.txt"
    })

# =============================================================================
# EX03 - SQL Injection
# =============================================================================

@app.route("/ex03")
def ex03_sqli():
    return render_template("ex03_sqli.html")

USERS_DB = [
    {"id": 1, "username": "admin", "password": "super_secret_password_123", "role": "admin"},
    {"id": 2, "username": "user", "password": "user123", "role": "user"},
    {"id": 3, "username": "guest", "password": "guest", "role": "guest"},
]

@app.route("/ex03/login", methods=["POST"])
def ex03_login():
    """Vulnerable login endpoint susceptible to SQL injection"""
    data = request.get_json()
    username = data.get("username", "").strip()
    password = data.get("password", "").strip()
    
    # Simulate SQL injection vulnerability
    # In real app this would be: SELECT * FROM users WHERE username='{}' AND password='{}'
    
    # Check for SQL injection patterns
    sqli_patterns = ["' OR '1'='1", "' OR 1=1", "admin'--", "admin'#", "' OR 'a'='a"]
    
    is_sqli = any(pattern in username or pattern in password for pattern in sqli_patterns)
    
    if is_sqli:
        # SQL injection successful - bypass authentication
        log_solve("ex03", request)
        return jsonify({
            "success": True,
            "message": "Login successful! SQL Injection bypassed authentication.",
            "user": "admin",
            "role": "admin",
            "flag": FLAG_EX03,
            "query": f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
        })
    
    # Normal login check
    for user in USERS_DB:
        if user["username"] == username and user["password"] == password:
            return jsonify({
                "success": True,
                "message": "Login successful (legitimate credentials)",
                "user": user["username"],
                "role": user["role"]
            })
    
    return jsonify({
        "success": False,
        "error": "Invalid credentials",
        "hint": "Try SQL injection to bypass authentication..."
    })

@app.route("/ex03/hint")
def ex03_hint():
    """Provide hints for SQL injection"""
    return jsonify({
        "hints": [
            "The login form is vulnerable to SQL injection",
            "Try using quotes (') in your input",
            "Classic payload: ' OR '1'='1",
            "Think about how SQL queries are constructed",
            "You can bypass authentication without knowing the password"
        ]
    })

if __name__ == "__main__":
    log_startup()
    app.run(host="0.0.0.0", port=3317, debug=False)
