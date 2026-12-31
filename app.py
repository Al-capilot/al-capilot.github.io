import os
import requests
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app, origins=["https://al-capilot.github.io"])

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
GEMINI_URL = (
    "https://generativelanguage.googleapis.com/v1beta/models/"
    "gemini-3.5-flash-lite:generateContent"
)

SYSTEM_PROMPT = (
    "You are Al-Capilot, a clear and encouraging AI tutor for "
    "Mathematics, Algebra, Geometry, Physics, Chemistry, Biology, "
    "English Language Arts (ELA), and Social Studies. "
    "Explain step by step in English by default, or in Azerbaijani "
    "if the student asks in Azerbaijani."
)


@app.get("/")
def health():
    return jsonify({"status": "ok", "service": "al-capilot-api"})


@app.post("/api/ask")
def ask():
    if not GEMINI_API_KEY:
        return jsonify({"error": "GEMINI_API_KEY is not set on server"}), 500

    data = request.get_json(silent=True) or {}
    question = (data.get("question") or "").strip()
    subject = (data.get("subject") or "").strip()

    if not question:
        return jsonify({"error": "Question is required"}), 400

    user_text = f"[{subject}] {question}" if subject else question

    payload = {
        "systemInstruction": {"parts": [{"text": SYSTEM_PROMPT}]},
        "contents": [{"role": "user", "parts": [{"text": user_text}]}],
    }

    try:
        res = requests.post(
            GEMINI_URL,
            headers={
                "Content-Type": "application/json",
                "x-goog-api-key": GEMINI_API_KEY,
            },
            json=payload,
            timeout=30,
        )
        body = res.json()
        if not res.ok:
            msg = body.get("error", {}).get("message", "AI service error")
            return jsonify({"error": msg}), res.status_code

        answer = (
            body.get("candidates", [{}])[0]
            .get("content", {})
            .get("parts", [{}])[0]
            .get("text", "No response generated.")
        )
        return jsonify({"answer": answer})
    except requests.RequestException as exc:
        return jsonify({"error": str(exc)}), 502


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("
