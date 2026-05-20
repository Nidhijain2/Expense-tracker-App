import bcrypt
import uuid
from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from db import get_conn

auth_bp = Blueprint("auth", __name__)

@auth_bp.post("/register")
def register():
    data = request.json
    username = data.get("username", "").strip()
    password = data.get("password", "")

    if not username or not password:
        return jsonify({"error": "Username and password required"}), 400

    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

    try:
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO users (username, password) VALUES (%s, %s) RETURNING id",
                    (username, hashed)
                )
                conn.commit()
        return jsonify({"message": "Registered successfully"}), 201
    except Exception:
        return jsonify({"error": "Username already taken"}), 409


@auth_bp.post("/login")
def login():
    data = request.json
    username = data.get("username", "").strip()
    password = data.get("password", "")

    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT id, password FROM users WHERE username = %s", (username,))
            user = cur.fetchone()

    if not user or not bcrypt.checkpw(password.encode(), user["password"].encode()):
        return jsonify({"error": "Invalid credentials"}), 401

    # JWT for Flask session + MCP token for the MCP server
    jwt_token = create_access_token(identity=str(user["id"]))

    # Get a fresh MCP token by calling the MCP server login
    import requests as req
    from config import Config
    mcp_resp = req.post(f"{Config.MCP_SERVER_URL}/login", json={
        "username": username,
        "password": password
    })
    mcp_token = mcp_resp.json().get("token") if mcp_resp.ok else None

    return jsonify({
        "jwt": jwt_token,
        "mcp_token": mcp_token,
        "username": username
    })


@auth_bp.post("/logout")
@jwt_required()
def logout():
    # Optionally call MCP server logout with stored mcp_token
    return jsonify({"message": "Logged out"})
