import os
import requests
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app, origins=["https://al-capilot.github.io"])

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
GEMINI_MODELS = [
    os.environ.get("GEMINI_MODEL", "gemini-3.8-flash"),
    "gemini-3.6-flash",
]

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

    last_error = "AI service error"
    last_status = 502

    for model in GEMINI_MODELS:
        url = (
            f"https://generativelanguage.googleapis.com/v1beta/models/"
            f"{model}:generateContent"
        )
        try:
            res = requests.post(
                url,
                headers={
                    "Content-Type": "application/json",
                    "x-goog-api-key": GEMINI_API_KEY,
                },
                json=payload,
                timeout=30,
            )
            body = res.json()
            if res.ok:
                answer = (
                    body.get("candidates", [{}])[0]
                    .get("content", {})
                    .get("parts", [{}])[0]
                    .get("text", "No response generated.")
                )
                return jsonify({"answer": answer, "model": model})

            last_error = body.get("error", {}).get("message", "AI service error")
            last_status = res.status_code
        except requests.RequestException as exc:
            last_error = str(exc)
            last_status = 502

    return jsonify({"error": last_error}), last_status


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
