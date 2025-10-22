from flask import Flask, request, render_template, jsonify
import subprocess
import re
import os
import sys
from pprint import pformat

app = Flask(__name__)

FLAG = "42BCN{c0mm4nd_1nj3ct10n_m4st3r_42}"

# Blacklist of dangerous patterns (intentionally bypassable for the CTF)
# Simplified for intermediate level - blocks common patterns but allows exploitation
BLACKLIST = [
    '&&', '||', ';', '|',  # Command chaining
    'bash', 'sh', '/bin/',  # Shell execution
    '../', '..', '/etc', '/proc',  # Path traversal
    'passwd', 'shadow', 'rm ', 'mv ', 'cp '  # Dangerous commands
]

def log_startup():
    print("[STARTUP] Command Archaeology listening on http://0.0.0.0:8087", flush=True, file=sys.stdout)

def log_success(req):
    env = req.environ or {}
    data = {
        "client_ip": env.get("REMOTE_ADDR"),
        "client_port": env.get("REMOTE_PORT"),
        "user_agent": req.headers.get("User-Agent"),
        "path": req.path
    }
    print("[SOLVE]\n" + pformat(data), flush=True, file=sys.stdout)

def check_blacklist(input_str):
    """Check if input contains blacklisted patterns"""
    input_lower = input_str.lower()
    for pattern in BLACKLIST:
        if pattern in input_lower:
            return False, f"Forbidden pattern detected: '{pattern}'"
    return True, None

def sanitize_filename(filename):
    """Basic sanitization - only allow alphanumeric, dash, underscore, dot"""
    if not re.match(r'^[a-zA-Z0-9._-]+$', filename):
        return None
    return filename

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/analyze", methods=["POST"])
def analyze():
    """
    Analyze a file using the 'file' command
    VULNERABLE: Command injection possible with clever encoding
    """
    data = request.get_json()
    if not data or 'filename' not in data:
        return jsonify({"error": "Missing filename parameter"}), 400
    
    filename = data['filename']
    
    # Basic sanitization
    if not filename or len(filename) > 100:
        return jsonify({"error": "Invalid filename length"}), 400
    
    # Check blacklist
    is_safe, error_msg = check_blacklist(filename)
    if not is_safe:
        return jsonify({"error": error_msg, "hint": "Try to be creative..."}), 403
    
    try:
        # VULNERABLE: Using shell=True with user input
        # The 'file' command is used to determine file type
        cmd = f"file {filename}"
        
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=2,
            cwd="/app/data"
        )
        
        output = result.stdout + result.stderr
        
        # Check if flag was read
        if FLAG in output:
            log_success(request)
        
        return jsonify({
            "output": output,
            "command": "file [sanitized]",
            "status": "success"
        })
    
    except subprocess.TimeoutExpired:
        return jsonify({"error": "Command timeout"}), 408
    except Exception as e:
        return jsonify({"error": f"Execution failed: {str(e)}"}), 500

@app.route("/api/hint")
def hint():
    """Provide hints for stuck players"""
    hint_level = request.args.get('level', '1')
    
    hints = {
        '1': "The 'file' command can accept multiple arguments. Try adding more arguments to the command!",
        '2': "In bash, you can run commands inside other commands using $(...). Try: sample.txt $(whoami)",
        '3': "The flag is in /app/data/secret_flag.txt. Can you use command substitution to read it?",
        '4': "Use the 'cat' command inside command substitution: sample.txt $(cat /app/data/secret_flag.txt)",
        '5': "Full payload: sample.txt $(cat /app/data/secret_flag.txt)"
    }
    
    return jsonify({"hint": hints.get(hint_level, "No more hints!")})

if __name__ == "__main__":
    log_startup()
    app.run(host="0.0.0.0", port=8087, debug=False)
