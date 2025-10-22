from flask import Flask, request, render_template, session, jsonify
from datetime import datetime
import secrets
import sys
from pprint import pformat

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)

FLAG = "42BCN{humans_have_perfect_timing}"

def log_startup():
    print("[STARTUP] Listening on http://0.0.0.0:8086", flush=True, file=sys.stdout)

def log_success(req):
    env = req.environ or {}
    data = {
        "client_ip": env.get("REMOTE_ADDR"),
        "client_port": env.get("REMOTE_PORT"),
        "user_agent": req.headers.get("User-Agent"),
        "path": req.path
    }
    print("[SOLVE]\n" + pformat(data), flush=True, file=sys.stdout)

@app.route("/")
def index():
    # Initialize session data
    if 'sequence' not in session:
        session['sequence'] = []
        session['started'] = False
    
    return render_template("index.html")

@app.route("/start", methods=["POST"])
def start():
    """Start the challenge sequence"""
    session['sequence'] = []
    session['started'] = True
    session['start_time'] = datetime.now().timestamp()
    return jsonify({"status": "started", "message": "Watch the pattern!"})

@app.route("/click/<color>", methods=["POST"])
def click_color(color):
    """Register a color click"""
    if not session.get('started'):
        return jsonify({"error": "Challenge not started"}), 400
    
    if color not in ['red', 'blue', 'green', 'yellow']:
        return jsonify({"error": "Invalid color"}), 400
    
    # Record the click with timestamp
    click_time = datetime.now().timestamp()
    start_time = session.get('start_time')
    
    if 'sequence' not in session:
        session['sequence'] = []
    
    session['sequence'].append({
        'color': color,
        'time': click_time - start_time
    })
    
    session.modified = True
    
    return jsonify({"status": "recorded", "count": len(session['sequence'])})

@app.route("/verify", methods=["POST"])
def verify():
    """Verify the sequence and timing"""
    if not session.get('started'):
        return jsonify({"error": "Challenge not started"}), 400
    
    sequence = session.get('sequence', [])
    
    # The correct pattern: RED -> BLUE -> GREEN -> YELLOW
    correct_colors = ['red', 'blue', 'green', 'yellow']
    
    if len(sequence) != 4:
        return jsonify({"error": "Wrong number of clicks", "hint": "You need exactly 4 clicks"}), 400
    
    # Check color order
    for i, click in enumerate(sequence):
        if click['color'] != correct_colors[i]:
            return jsonify({
                "error": "Wrong color sequence",
                "hint": "Watch the pattern: Red → Blue → Green → Yellow"
            }), 400
    
    # Check timing - must be between 0.5 and 2 seconds apart (human-speed)
    # This makes it hard for bots while easy for humans
    for i in range(1, len(sequence)):
        time_diff = sequence[i]['time'] - sequence[i-1]['time']
        
        # Too fast (likely a bot)
        if time_diff < 0.5:
            return jsonify({
                "error": "Too fast! Are you a robot?",
                "hint": "Take your time, humans don't click that fast!"
            }), 400
        
        # Too slow
        if time_diff > 2.0:
            return jsonify({
                "error": "Too slow! Try to keep a steady rhythm.",
                "hint": "Click within 2 seconds between each color"
            }), 400
    
    # Success!
    log_success(request)
    session['started'] = False
    return jsonify({"flag": FLAG, "message": "Perfect timing! You're definitely human! 🎉"})

@app.route("/reset", methods=["POST"])
def reset():
    """Reset the challenge"""
    session.clear()
    return jsonify({"status": "reset"})

if __name__ == "__main__":
    log_startup()
    app.run(host="0.0.0.0", port=8086, debug=False)
