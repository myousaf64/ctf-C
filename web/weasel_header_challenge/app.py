from flask import Flask, request, render_template, make_response

app = Flask(__name__)

# --- ADMIN (do not publish to players) ---
FLAG = "42BCN[WEASEL]{header_found_2a}"
HEADER_NAME = "X-Discovery-Key"
HEADER_VALUE = "open-me"
# -----------------------------------------

@app.route("/")
def index():
    # Player page: NO spoilers
    return render_template("index.html")

@app.route("/check")
def check():
    # Only reveal flag if the exact header is present
    if request.headers.get(HEADER_NAME) == HEADER_VALUE:
        resp = make_response(FLAG, 200)
        resp.mimetype = "text/plain"
        return resp
    # Be coy: look like a normal 404 if header missing/wrong
    resp = make_response("Not Found", 404)
    resp.mimetype = "text/plain"
    return resp

if __name__ == "__main__":
    # Run on 5001 as requested
    app.run(host="0.0.0.0", port=5001, debug=False)
