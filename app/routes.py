from flask import Blueprint, request, jsonify

routes = Blueprint("routes", __name__)

@routes.get("/health")
def health():
    return jsonify(status="healthy")

@routes.post("/api/chat")
def chat():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify(error="Invalid JSON"), 400

    message = data.get("message")

    if not isinstance(message, str) or not message.strip():
        return jsonify(error="Invalid message"), 400

    if len(message) > 1000:
        return jsonify(error="Message too long"), 400

    return jsonify(response="Track your income and expenses.")