from flask import Flask, request, render_template, jsonify, make_response
import jwt
import datetime
import sys
from pprint import pformat
import hashlib

app = Flask(__name__)

FLAG = "42BCN{jwt_t1m3_tr4v3l_m4st3r_2024}"

# Weak secret for HS256 (intentionally weak for dictionary attack)
SECRET_KEY = "secret123"

# Public key for RS256 (stored in app, not exposed initially)
# This is a trap - players might think they need RS256
RSA_PUBLIC_KEY = """-----BEGIN PUBLIC KEY-----
MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQC7VJTUt9Us8cKjMzEfYyjiWA4R
4ypbHrYi5Us7f6WhZl1pQofLvSdMcJqjJiPmYwq6bCFmKxUaIxtqNqAivSe8LvRk
kfQZzPrQS7tQK2UHkYdN9SRlR+bHtVWqLWVXXvKp9rNMWQzOL6jq5Hp0vGf8BQKF
3aDMo7GaIXnRfLQKHwIDAQAB
-----END PUBLIC KEY-----"""

def log_startup():
    print("[STARTUP] Token Time Travel listening on http://0.0.0.0:8088", flush=True, file=sys.stdout)

def log_success(req):
    env = req.environ or {}
    data = {
        "client_ip": env.get("REMOTE_ADDR"),
        "client_port": env.get("REMOTE_PORT"),
        "user_agent": req.headers.get("User-Agent"),
        "path": req.path
    }
    print("[SOLVE]\n" + pformat(data), flush=True, file=sys.stdout)

def create_token(username, role="user", hours_valid=1):
    """Create a JWT token with expiration"""
    now = datetime.datetime.utcnow()
    payload = {
        "username": username,
        "role": role,
        "iat": now,  # Issued at
        "exp": now + datetime.timedelta(hours=hours_valid),  # Expiration
        "nbf": now  # Not before
    }
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/login", methods=["POST"])
def login():
    """Login endpoint - issues a basic user token"""
    data = request.get_json()
    username = data.get("username", "guest")
    
    # Sanitize username
    if not username or len(username) > 50:
        return jsonify({"error": "Invalid username"}), 400
    
    # Create a token valid for 1 hour with user role
    token = create_token(username, role="user", hours_valid=1)
    
    return jsonify({
        "token": token,
        "message": f"Welcome {username}! Your session token has been issued."
    })

@app.route("/api/admin", methods=["GET"])
def admin():
    """Admin endpoint - requires valid admin token"""
    auth_header = request.headers.get("Authorization")
    
    if not auth_header or not auth_header.startswith("Bearer "):
        return jsonify({"error": "Missing or invalid Authorization header"}), 401
    
    token = auth_header.split(" ")[1]
    
    try:
        # First check what algorithm is being used
        header = jwt.get_unverified_header(token)
        alg = header.get('alg', 'HS256')
        
        # VULNERABILITY: Accept "none" algorithm
        if alg == 'none':
            # Decode without verification for "none" algorithm
            decoded = jwt.decode(
                token,
                None,
                algorithms=["none"],
                options={
                    "verify_signature": False,
                    "verify_exp": True,
                    "verify_nbf": True,
                    "verify_iat": True
                }
            )
        else:
            # Normal verification for HS256/HS512
            decoded = jwt.decode(
                token, 
                SECRET_KEY, 
                algorithms=["HS256", "HS512"],
                options={
                    "verify_signature": True,
                    "verify_exp": True,
                    "verify_nbf": True,
                    "verify_iat": True
                }
            )
        
        username = decoded.get("username")
        role = decoded.get("role")
        
        # Check if user is admin
        if role != "admin":
            return jsonify({
                "error": "Access denied. Insufficient privileges."
            }), 403
        
        # Check if username is 'admin' (additional check)
        if username != "admin":
            return jsonify({
                "error": "Access denied. Invalid user."
            }), 403
        
        # Success! Log and return flag
        log_success(request)
        return jsonify({
            "flag": FLAG,
            "message": "Welcome, Administrator.",
            "status": "authenticated"
        })
    
    except jwt.ExpiredSignatureError:
        return jsonify({
            "error": "Token expired"
        }), 401
    
    except jwt.InvalidTokenError as e:
        return jsonify({
            "error": "Invalid token"
        }), 401
    
    except Exception as e:
        return jsonify({
            "error": "Authentication failed"
        }), 401

@app.route("/api/verify", methods=["POST"])
def verify():
    """Verify a token and show its contents (debugging endpoint)"""
    data = request.get_json()
    token = data.get("token")
    
    if not token:
        return jsonify({"error": "Missing token"}), 400
    
    try:
        # Decode without verification to show contents
        decoded = jwt.decode(token, options={"verify_signature": False})
        
        # Also show the header
        header = jwt.get_unverified_header(token)
        
        return jsonify({
            "header": header,
            "payload": decoded
        })
    
    except Exception as e:
        return jsonify({
            "error": "Could not decode token"
        }), 400

@app.route("/api/pubkey")
def pubkey():
    """Red herring - expose public key to mislead players"""
    return jsonify({
        "public_key": RSA_PUBLIC_KEY,
        "note": "This is the RSA public key used for RS256 signatures."
    })

if __name__ == "__main__":
    log_startup()
    app.run(host="0.0.0.0", port=8088, debug=False)
