import os
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-change-me")

MESSAGES = []

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/messages")
def get_messages():
    after = int(request.args.get("after", 0))
    return jsonify({"messages": MESSAGES[after:], "total": len(MESSAGES)})

@app.route("/send", methods=["POST"])
def send_message():
    data = request.get_json(silent=True) or {}
    user = str(data.get("user", "")).strip()[:40]
    text = str(data.get("text", "")).strip()[:500]
    if user and text:
        MESSAGES.append({"user": user, "text": text})
    return jsonify({"ok": True, "total": len(MESSAGES)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
