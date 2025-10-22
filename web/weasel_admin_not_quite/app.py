from flask import Flask, request, render_template, make_response
from pprint import pformat
import sys

app = Flask(__name__)

FLAG = "flag{admin_console_access_granted}"

def log_startup():
    # Pretty print where we are listening (helpful in logs)
    info = {
        "listening_on": "http://0.0.0.0:8080",
        "container": True,
        "app": "weasel_admin_not_quite"
    }
    print("[STARTUP]\n" + pformat(info), flush=True, file=sys.stdout)

def log_login_success(req: "request"):
    # Try to capture IP/port directly; also consider reverse-proxy headers
    environ = req.environ or {}
    client_ip = req.headers.get("X-Forwarded-For", "").split(",")[0].strip() or environ.get("REMOTE_ADDR")
    client_port = environ.get("REMOTE_PORT")
    ua = req.headers.get("User-Agent")
    data = {
        "client_ip": client_ip,
        "client_port": client_port,
        "x_forwarded_for": req.headers.get("X-Forwarded-For"),
        "user_agent": ua,
        "path": req.path
    }
    print("[LOGIN SUCCESS]\n" + pformat(data), flush=True, file=sys.stdout)

@app.route('/')
def index():
    return render_template('index.html')

# Accept custom method and also accept X-HTTP-Method-Override: LOGIN
@app.route('/login', methods=['GET', 'POST', 'LOGIN'])
def login():
    override = request.headers.get('X-HTTP-Method-Override', '').upper()
    method = request.environ.get('REQUEST_METHOD', '').upper()

    if method == 'LOGIN' or override == 'LOGIN':
        # Log successful attempt with pretty-printed IP/port and other context
        log_login_success(request)
        return make_response(FLAG, 200)

    return make_response('Invalid credentials', 401)

if __name__ == '__main__':
    log_startup()
    # Bind to 0.0.0.0 so Docker exposes it
    app.run(host='0.0.0.0', port=8080)
