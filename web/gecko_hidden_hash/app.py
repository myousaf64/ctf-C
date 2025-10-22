from flask import Flask, request, render_template, make_response
from pprint import pformat
import sys

app = Flask(__name__)

FLAG = "flag{hashes_arent_hiding}"
CORRECT_PASSWORD = "password"  # SHA1 known common hash

def log_startup():
    print("[STARTUP] Listening on http://0.0.0.0:8082", flush=True, file=sys.stdout)

def log_success(req):
    environ = req.environ or {}
    client_ip = environ.get("REMOTE_ADDR")
    client_port = environ.get("REMOTE_PORT")
    ua = req.headers.get("User-Agent")
    data = {"client_ip": client_ip, "client_port": client_port, "user_agent": ua}
    print("[SOLVE]\n" + pformat(data), flush=True, file=sys.stdout)

@app.route("/", methods=["GET", "POST"])
def index():
    message = ""
    if request.method == "POST":
        guess = request.form.get("guess", "")
        if guess == CORRECT_PASSWORD:
            log_success(request)
            message = FLAG
        else:
            message = "Nope, that's not it."
    return render_template("index.html", message=message)

if __name__ == "__main__":
    log_startup()
    app.run(host="0.0.0.0", port=8082)
