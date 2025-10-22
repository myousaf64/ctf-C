from flask import Flask, request, render_template, Response, make_response
from pprint import pformat
import sys

app = Flask(__name__)

FLAG = "42BCN{search_engines_arent_the_only_crawlers}"
SECRET_PATH = "/admin-please-ignore/flag.txt"

def log_startup():
    info = {
        "challenge": "weasel_robots_never_lie",
        "listening_on": "http://0.0.0.0:8084"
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
    # Minimal home page with no links to the secret path
    return render_template("index.html")

@app.route("/robots.txt")
def robots():
    # Disallow the secret directory so curious students check it
    body = f"""User-agent: *
Disallow: /admin-please-ignore/
# Friendly crawlers only!"""
    return Response(body, mimetype="text/plain")

# Directory root now returns a subtle HTML hint pointing toward a small text file
@app.route("/admin-please-ignore/")
def hide_dir():
    html = """
    <!doctype html>
    <html><head><meta charset="utf-8"><title>Nothing to see</title>
    <style>body{font-family:system-ui;background:#f3f4f6;margin:0}
    .box{max-width:600px;margin:64px auto;padding:24px;background:#fff;border-radius:10px;box-shadow:0 10px 24px rgba(0,0,0,.08)}
    p.hint{color:#6b7280}</style></head>
    <body><div class="box">
      <h1>Restricted Staging Area</h1>
      <p>Directory listing is disabled.</p>
      <p class="hint">If you knew the <em>exact</em> filename, you could fetch it directly.
      Think small, plain text, and… a little <strong>flag</strong> perhaps?</p>
      <p class="hint">Example: try guessing a descriptive name with a <code>.txt</code> extension.</p>
    </div></body></html>
    """
    return Response(html, mimetype="text/html", status=200)

# The actual flag endpoint (found by reading robots.txt and following the hint)
@app.route("/admin-please-ignore/flag.txt")
def flag_txt():
    log_flag_access(request)
    return make_response(FLAG + "\n", 200)

if __name__ == "__main__":
    log_startup()
    app.run(host="0.0.0.0", port=8084)
