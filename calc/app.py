
from flask import Flask, request, jsonify, send_from_directory
import secrets

app = Flask(__name__, static_folder="./frontend", static_url_path="")

# In-memory database
users = {}

# Active login sessions
sessions = {}


# Serve frontend
@app.route("/")
def home():
    return send_from_directory(app.static_folder, "index.html")


# Signup
@app.route("/signup/", methods=["POST"])
def signup():
    data = request.get_json() or {}
    email = data.get("email", "").strip().lower()

    if not email:
        return jsonify(error="Email is required"), 400

    if email in users:
        return jsonify(error="User already registered"), 409

    users[email] = {"email": email}

    return jsonify(message="Signup successful"), 201


# Login
@app.route("/login/", methods=["POST"])
def login():
    data = request.get_json() or {}
    email = data.get("email", "").strip().lower()

    if email not in users:
        return jsonify(error="User not registered"), 404

    token = secrets.token_hex(16)
    sessions[token] = email

    return jsonify(
        message="Login successful",
        token=token,
        email=email
    )


# Logout
@app.route("/logout/", methods=["POST"])
def logout():
    token = request.headers.get("Authorization", "").replace("Bearer ", "")

    if token not in sessions:
        return jsonify(error="Not logged in"), 401

    del sessions[token]

    return jsonify(message="Logout successful")


# Calculator
@app.route("/operation/")
def operation():

    token = request.headers.get("Authorization", "").replace("Bearer ", "")

    if token not in sessions:
        return jsonify(error="Please login first"), 401

    try:
        num1 = float(request.args.get("num1"))
        num2 = float(request.args.get("num2"))
    except (TypeError, ValueError):
        return jsonify(error="Please enter valid numbers"), 400

    op = request.args.get("operation")

    if op == "add":
        result = num1 + num2
    elif op == "sub":
        result = num1 - num2
    elif op == "mul":
        result = num1 * num2
    elif op == "div":
        if num2 == 0:
            return jsonify(error="Cannot divide by zero"), 400
        result = num1 / num2
    else:
        return jsonify(error="Invalid operation"), 400

    return jsonify(result=result)


if __name__ == "__main__":
    app.run(debug=True)
