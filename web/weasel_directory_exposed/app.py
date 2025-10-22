from flask import Flask, request, render_template, jsonify, Response
from pprint import pformat
import sys

app = Flask(__name__)

FLAG = "42BCN{directory_listing_exposes_secrets}"

def log_startup():
    info = {
        "challenge": "weasel_directory_exposed",
        "listening_on": "http://0.0.0.0:3400"
    }
    print("[STARTUP]\n" + pformat(info), flush=True, file=sys.stdout)

def log_flag_access(req):
    env = req.environ or {}
    data = {
        "client_ip": env.get("REMOTE_ADDR"),
        "client_port": env.get("REMOTE_PORT"),
        "user_agent": req.headers.get("User-Agent"),
        "path": req.path
    }
    print("[FLAG ACCESS]\n" + pformat(data), flush=True, file=sys.stdout)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/files")
def list_root():
    """Root directory listing"""
    files = [
        {"name": "index.html", "type": "file", "size": "3.2 KB", "modified": "2025-10-15"},
        {"name": "about.html", "type": "file", "size": "2.1 KB", "modified": "2025-10-14"},
        {"name": "contact.html", "type": "file", "size": "1.8 KB", "modified": "2025-10-13"},
        {"name": "assets", "type": "directory", "size": "-", "modified": "2025-10-10"},
        {"name": "uploads", "type": "directory", "size": "-", "modified": "2025-10-12"},
        {"name": ".backup", "type": "directory", "size": "-", "modified": "2025-09-28"},
    ]
    return jsonify({"path": "/", "files": files})

@app.route("/api/files/assets")
def list_assets():
    """Assets directory"""
    files = [
        {"name": "logo.png", "type": "file", "size": "45 KB", "modified": "2025-10-10"},
        {"name": "banner.jpg", "type": "file", "size": "128 KB", "modified": "2025-10-10"},
        {"name": "style.css", "type": "file", "size": "12 KB", "modified": "2025-10-11"},
    ]
    return jsonify({"path": "/assets", "files": files})

@app.route("/api/files/uploads")
def list_uploads():
    """Uploads directory"""
    files = [
        {"name": "photo1.jpg", "type": "file", "size": "256 KB", "modified": "2025-10-12"},
        {"name": "photo2.jpg", "type": "file", "size": "189 KB", "modified": "2025-10-12"},
        {"name": "document.pdf", "type": "file", "size": "1.2 MB", "modified": "2025-10-11"},
    ]
    return jsonify({"path": "/uploads", "files": files})

@app.route("/api/files/.backup")
def list_backup():
    """Hidden backup directory - contains the flag"""
    files = [
        {"name": "config.old", "type": "file", "size": "1.1 KB", "modified": "2025-09-28"},
        {"name": "database.sql.bak", "type": "file", "size": "892 KB", "modified": "2025-09-25"},
        {"name": "credentials.txt", "type": "file", "size": "247 B", "modified": "2025-09-20"},
        {"name": "flag.txt", "type": "file", "size": "52 B", "modified": "2025-09-15"},
    ]
    return jsonify({"path": "/.backup", "files": files})

@app.route("/api/files/.backup/flag.txt")
def get_flag():
    """Retrieve the flag file"""
    log_flag_access(request)
    return Response(FLAG + "\n", mimetype="text/plain")

@app.route("/api/files/.backup/config.old")
def get_config():
    content = """# Old Configuration File
# Migrated to new system on 2025-09-28
database_host=old-db-server.internal
database_port=5432
# See flag.txt for completion proof
"""
    return Response(content, mimetype="text/plain")

@app.route("/api/files/.backup/credentials.txt")
def get_credentials():
    content = """# Deprecated Credentials
# DO NOT USE - System decommissioned
username: legacy_admin
password: [REDACTED]
# Flag stored in flag.txt
"""
    return Response(content, mimetype="text/plain")

if __name__ == "__main__":
    log_startup()
    app.run(host="0.0.0.0", port=3400, debug=False)
