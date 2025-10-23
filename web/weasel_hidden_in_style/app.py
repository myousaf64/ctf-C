from flask import Flask, render_template, make_response, request
from pprint import pformat
import sys

app = Flask(__name__)

FLAG = "flag{css_comments_reveal_hidden_paths}"
SECRET_PATH = "/hidden-weasel-vault"

def log_startup():
    info = {
        "challenge": "weasel_hidden_in_style",
        "listening_on": "http://0.0.0.0:8085"
    }
    print("[STARTUP]\\n" + pformat(info), flush=True, file=sys.stdout)

def log_flag_access(req):
    env = req.environ or {}
    data = {
        "client_ip": env.get("REMOTE_ADDR"),
        "client_port": env.get("REMOTE_PORT"),
        "user_agent": req.headers.get("User-Agent"),
        "path": req.path
    }
    print("[FLAG ACCESS]\\n" + pformat(data), flush=True, file=sys.stdout)

@app.route("/")
def index():
    return render_template("index.html")

@app.route(SECRET_PATH)
def flag_page():
    log_flag_access(request)
    return make_response(FLAG + "\\n", 200)

if __name__ == "__main__":
    log_startup()
    app.run(host="0.0.0.0", port=8085)
