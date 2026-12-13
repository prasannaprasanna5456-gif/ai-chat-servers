import os
from flask import Flask, request, jsonify, render_template_string
from google import genai

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>AI Chat</title>
  <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
  <style>
    body { font-family: Arial, sans-serif; max-width: 600px; margin: 30px auto; padding: 15px; background: #111; color: #fff; }
    #chat { border: 1px solid #333; padding: 12px; height: 350px; overflow-y: auto; margin-bottom: 12px; border-radius: 8px; background: #1c1c1c; }
    .msg { margin: 8px 0; padding: 8px 12px; border-radius: 8px; }
    .user { background: #2563eb; text-align: right; }
    .bot { background: #27272a; }
    .bot p { margin: 4px 0; }
    .row { display: flex; gap: 8px; }
    input { flex: 1; padding: 10px; border-radius: 6px; border: 1px solid #444; background: #222; color: #fff; }
    button { padding: 10px 16px; border-radius: 6px; border: none; background: #16a34a; color: #fff; cursor: pointer; }
  </style>
</head>
<body>
  <h2>Gemini AI Chat</h2>
  <div id="chat"></div>
  <div class="row">
    <input id="msg" type="text" placeholder="Type a message..." />
    <button onclick="sendMsg()">Send</button>
  </div>

  <script>
    async function sendMsg() {
      const input = document.getElementById("msg");
      const chat = document.getElementById("chat");
      const text = input.value.trim();
      if (!text) return;

      chat.innerHTML += `<div class="msg user"><b>You:</b> ${text}</div>`;
      input.value = "";
      chat.scrollTop = chat.scrollHeight;

      const res = await fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: text })
      });
      const data = await res.json();
      const rawReply = data.reply || data.error || "No response";
      const formattedReply = data.reply ? marked.parse(rawReply) : rawReply;
      chat.innerHTML += `<div class="msg bot"><b>AI:</b> ${formattedReply}</div>`;
      chat.scrollTop = chat.scrollHeight;
    }
  </script>
</body>
</html>
"""

def get_client():
    api_key = (os.environ.get("GEMINI_API_KEY") or "").strip()
    if not api_key:
        return None
    return genai.Client(api_key=api_key)

@app.route("/")
def home():
    return render_template_string(HTML_PAGE)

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
        model="gemini-3.5-flash-lite",
        contents=user_message,
    )
    return jsonify({"reply": response.text})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
