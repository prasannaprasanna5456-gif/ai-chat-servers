
import os
import base64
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
    input { flex: 1; padding: 10px; border-radius: 6px;
