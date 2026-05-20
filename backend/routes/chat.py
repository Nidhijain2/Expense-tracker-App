from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from agent.orchestrator import run_agent

chat_bp = Blueprint("chat", __name__)

@chat_bp.post("/chat")
@jwt_required()
def chat():
    data = request.json
    user_message = data.get("message", "").strip()
    mcp_token = data.get("mcp_token")        # passed from frontend after login
    history = data.get("history", [])        # frontend sends full chat history

    if not user_message:
        return jsonify({"error": "Message is required"}), 400

    if not mcp_token:
        return jsonify({"error": "MCP token missing — please log in again"}), 401

    result = run_agent(user_message, mcp_token, history)
    return jsonify(result)
