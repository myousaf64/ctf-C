from flask import Flask, request, render_template, make_response
from pprint import pformat
import base64, binascii, sys

app = Flask(__name__)

# The correct plaintext password students must recover:
SECRET_PHRASE = "open_ctf_rocks"
FLAG = "flag{layers_make_you_think}"

def log_startup():
    print("[STARTUP] Listening on http://0.0.0.0:8083", flush=True, file=sys.stdout)

def log_success(req):
    env = req.environ or {}
    data = {
        "client_ip": env.get("REMOTE_ADDR"),
        "client_port": env.get("REMOTE_PORT"),
        "user_agent": req.headers.get("User-Agent"),
        "path": req.path
    }
    print("[SOLVE]\n" + pformat(data), flush=True, file=sys.stdout)

@app.route("/", methods=["GET", "POST"])
def index():
    # Compute the displayed puzzle: HEX( Base64( SECRET ) )
    b64 = base64.b64encode(SECRET_PHRASE.encode()).decode()
    hex_of_b64 = binascii.hexlify(b64.encode()).decode()

    message = ""
    if request.method == "POST":
        guess = request.form.get("guess", "")
        if guess == SECRET_PHRASE:
            log_success(request)
            message = FLAG
        else:
            message = "Nope, try again."

    return render_template("index.html", hex_of_b64=hex_of_b64, message=message)

if __name__ == "__main__":
    log_startup()
    app.run(host="0.0.0.0", port=8083)
