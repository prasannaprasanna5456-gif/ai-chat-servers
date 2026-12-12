import os
from flask import Flask, request, jsonify
from google import genai

app = Flask(__name__)

def get_client():
    api_key = (os.environ.get("GEMINI_API_KEY") or "").strip()
    if not api_key:
        return None
    return genai.Client(api_key=api_key)

@app.route("/")
def home():
    has_key = bool((os.environ.get("GEMINI_API_KEY") or "").strip())
    return f"AI Chat Server is running! (API Key configured: {has_key})"

@app.route("/chat", methods=["POST"])
def chat():
    client = get_client()
    if client is None:
        return jsonify({"error": "GEMINI_API_KEY is missing in Render Environment"}), 500

    data = request.get_json(silent=True) or {}
    user_message = (data.get("message") or "").strip()

    if not user_message:
        return jsonify({"error": "message is required"}), 400

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_message,
    )
    return jsonify({"reply": response.text})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

