import os
import base64
from io import BytesIO
from flask import Flask, request, jsonify
from google import genai

app = Flask(__name__)
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))


@app.route("/")
def home():
    return "NOVARA backend is running"


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    msg = data.get("message") or data.get("prompt") or ""
    if not msg.strip():
        return jsonify({"error": "Empty message"}), 400

    res = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=msg,
    )
    return jsonify({"reply": res.text or ""})


@app.route("/generate-image", methods=["POST"])
def generate_image():
    data = request.get_json(silent=True) or {}
    prompt = data.get("prompt") or data.get("message") or ""
    if not prompt.strip():
        return jsonify({"error": "Empty prompt"}), 400

    result = client.models.generate_images(
        model="imagen-3.0-generate-002",
        prompt=prompt,
    )
    img_bytes = result.generated_images[0].image.image_bytes
    b64 = base64.b64encode(img_bytes).decode("utf-8")
    return jsonify({"image_base64": b64})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
