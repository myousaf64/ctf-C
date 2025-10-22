from flask import Flask, request, render_template, jsonify, Response
from pprint import pformat
import sys
import os

app = Flask(__name__)

FLAG = "42BCN{path_traversal_escapes_constraints}"

def log_startup():
    info = {
        "challenge": "weasel_path_escape",
        "listening_on": "http://0.0.0.0:3402"
    }
    print("[STARTUP]\n" + pformat(info), flush=True, file=sys.stdout)

def log_flag_access(req):
    env = req.environ or {}
    data = {
        "client_ip": env.get("REMOTE_ADDR"),
        "client_port": env.get("REMOTE_PORT"),
        "user_agent": req.headers.get("User-Agent"),
        "path": req.path,
        "filename": request.args.get("file", "")
    }
    print("[FLAG ACCESS]\n" + pformat(data), flush=True, file=sys.stdout)

# Simulated public files
PUBLIC_FILES = {
    "welcome.txt": "Welcome to our document viewer!\nYou can view public documents here.\n\nAvailable files:\n- welcome.txt\n- about.txt\n- terms.txt",
    "about.txt": "About Our Service\n\nWe provide secure document viewing for authorized users.\nAll files are stored in the /public directory.\n\nFor support, contact admin@example.com",
    "terms.txt": "Terms of Service\n\n1. Use this service responsibly\n2. Do not attempt unauthorized access\n3. Report security issues to security@example.com\n\nLast updated: October 2025"
}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/view")
def view_file():
    filename = request.args.get("file", "")
    
    if not filename:
        return jsonify({
            "error": "No filename provided",
            "hint": "Use ?file=filename.txt"
        }), 400
    
    # Check if it's a public file first
    if filename in PUBLIC_FILES:
        return jsonify({
            "filename": filename,
            "content": PUBLIC_FILES[filename],
            "status": "success"
        })
    
    # Check for path traversal attempts
    if "../" in filename or "..\\" in filename:
        # Vulnerable to path traversal!
        
        # Simulate finding the flag file
        if "flag" in filename.lower():
            log_flag_access(request)
            return jsonify({
                "filename": filename,
                "content": f"[SENSITIVE FILE - Should not be accessible!]\n\n{FLAG}\n\nThis file is located outside the public directory.\nPath traversal vulnerability exploited successfully!",
                "status": "success",
                "warning": "Path traversal detected - accessing restricted file!"
            })
        else:
            # Other system files
            return jsonify({
                "filename": filename,
                "content": "[SYSTEM FILE]\n\nAccess denied or file not found.\nYou're on the right track with path traversal.\nTry looking for flag-related files...",
                "status": "success"
            })
    
    # File not found
    return jsonify({
        "error": "File not found",
        "hint": "Available public files: welcome.txt, about.txt, terms.txt"
    }), 404

if __name__ == "__main__":
    log_startup()
    app.run(host="0.0.0.0", port=3402, debug=False)
