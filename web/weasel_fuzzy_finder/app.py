from flask import Flask, request, render_template, jsonify, Response
from pprint import pformat
import sys

app = Flask(__name__)

FLAG = "42BCN{fuzzing_finds_forgotten_endpoints}"
HIDDEN_PATH = "archived_projects_2024"

def log_startup():
    info = {
        "challenge": "weasel_fuzzy_finder",
        "listening_on": "http://0.0.0.0:3401"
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

@app.route("/about")
def about():
    return "About Page - Nothing interesting here"

@app.route("/contact")
def contact():
    return "Contact Page - Email: contact@example.com"

@app.route("/products")
def products():
    return "Products Page - Our product catalog"

@app.route("/services")
def services():
    return "Services Page - What we offer"

# The hidden endpoint that must be found through fuzzing
@app.route(f"/{HIDDEN_PATH}")
def hidden_directory():
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Archived Projects</title>
        <style>
            body {{ font-family: system-ui; background: #f3f4f6; padding: 40px; }}
            .container {{ max-width: 700px; margin: 0 auto; background: white; 
                         padding: 30px; border-radius: 10px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); }}
            h1 {{ color: #1f2937; }}
            .file-list {{ margin-top: 20px; }}
            .file-item {{ padding: 12px; background: #f9fafb; margin: 8px 0; 
                         border-radius: 6px; cursor: pointer; }}
            .file-item:hover {{ background: #e5e7eb; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>📦 Archived Projects Directory</h1>
            <p>This directory contains old project files from 2024.</p>
            <div class="file-list">
                <div class="file-item" onclick="window.location.href='/{HIDDEN_PATH}/flag.txt'">
                    📄 flag.txt
                </div>
                <div class="file-item">📄 project_notes.txt</div>
                <div class="file-item">📄 old_credentials.bak</div>
            </div>
        </div>
    </body>
    </html>
    """
    return html

@app.route(f"/{HIDDEN_PATH}/flag.txt")
def get_flag():
    log_flag_access(request)
    return Response(FLAG + "\n", mimetype="text/plain")

# Return 404 for all other paths to make fuzzing necessary
@app.errorhandler(404)
def not_found(e):
    return "404 Not Found", 404

if __name__ == "__main__":
    log_startup()
    app.run(host="0.0.0.0", port=3401, debug=False)
