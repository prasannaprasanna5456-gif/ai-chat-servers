import os
import base64
from flask import Flask, request, jsonify, Response
from google import genai

app = Flask(__name__)
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))


@app.route("/")
def home():
    return "NOVARA backend is running"


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    msg = data.get("message") or data.get("prompt") or request.get_data(as_text=True) or ""
    if not msg.strip():
        return "Empty message", 400

    res = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=msg.strip(),
    )
    return res.text or "No reply"


@app.route("/generate-image", methods=["POST"])
def generate_image():
    data = request.get_json(silent=True) or {}
    prompt = data.get("prompt") or data.get("message") or request.get_data(as_text=True) or ""
    if not prompt.strip():
        return "Empty prompt", 400

    result = client.models.generate_images(
        model="imagen-3.0-generate-002",
        prompt=prompt.strip(),
    )
    img_bytes = result.generated_images[0].image.image_bytes
    return Response(img_bytes, mimetype="image/png")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
