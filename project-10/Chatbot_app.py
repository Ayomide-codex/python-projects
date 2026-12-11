from flask import Flask, jsonify, request
from chatbot import FALLBACK, find_best_answer, load_faqs

# This file is already finished. It puts your chatbot on a web page and an API.
# You do not need to change it.

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>FAQ Chatbot</title>
<style>
  body { font-family: sans-serif; max-width: 600px; margin: 2rem auto; padding: 0 1rem; }
  #chat { border: 1px solid #ccc; border-radius: 8px; padding: 1rem; min-height: 200px; margin-bottom: 1rem; }
  .me { color: #0645ad; margin: 0.5rem 0; }
  .bot { margin: 0.5rem 0; }
  form { display: flex; gap: 0.5rem; }
  input { flex: 1; padding: 0.5rem; }
</style>
</head>
<body>
<h1>Ask us a question</h1>
<div id="chat"></div>
<form id="form">
  <input id="question" placeholder="Type your question" autocomplete="off">
  <button>Ask</button>
</form>
<script>
  const chat = document.getElementById("chat");
  function add(cssClass, text) {
    const p = document.createElement("p");
    p.className = cssClass;
    p.textContent = text;
    chat.appendChild(p);
  }
  document.getElementById("form").addEventListener("submit", async (event) => {
    event.preventDefault();
    const input = document.getElementById("question");
    const question = input.value.trim();
    if (!question) return;
    add("me", "You: " + question);
    input.value = "";
    try {
      const response = await fetch("/ask", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: question })
      });
      const data = await response.json();
      add("bot", "Bot: " + (data.answer || data.error));
    } catch (error) {
      add("bot", "Bot: Could not reach the server.");
    }
  });
</script>
</body>
</html>
"""

def create_app(faqs):
    app = Flask(__name__)

    @app.route("/", methods=["GET"])
    def home():
        return PAGE

    @app.route("/faqs", methods=["GET"])
    def list_faqs():
        return jsonify([faq["question"] for faq in faqs]), 200

    @app.route("/ask", methods=["POST"])
    def ask():
        data = request.get_json(silent=True)
        if not isinstance(data, dict) or not isinstance(data.get("question"), str) \
                or data["question"].strip() == "":
            return jsonify({"error": "Send JSON with a non-empty 'question'."}), 400
        match = find_best_answer(data["question"], faqs)
        if match is None:
            return jsonify({"answer": FALLBACK, "matched_question": None}), 200
        return jsonify({"answer": match["answer"], "matched_question": match["question"]}), 200

    return app

if __name__ == "__main__":
    app = create_app(load_faqs("faqs.json"))
    app.run(debug=True)