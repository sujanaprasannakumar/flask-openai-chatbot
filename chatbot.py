!pip install flask openai pyngrok --quiet

from flask import Flask, request, render_template_string, jsonify
import openai

openai.api_key = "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"  # Replace with your real API key

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>ChatGPT Web App</title>
  <style>
    body { font-family: Arial; background: #f5f5f5; display: flex; justify-content: center; padding-top: 50px; }
    .chat-container { width: 600px; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 0 10px rgba(0,0,0,0.1); }
    .chat-box { height: 400px; overflow-y: auto; border: 1px solid #ccc; padding: 10px; margin-bottom: 10px; background: #fafafa; }
    .chat-box div { margin-bottom: 10px; }
    .user { text-align: right; }
    .bot { text-align: left; }
    input[type="text"] { width: 85%; padding: 10px; border: 1px solid #ccc; border-radius: 5px; }
    button { padding: 10px; background: #10a37f; color: white; border: none; border-radius: 5px; cursor: pointer; }
  </style>
</head>
<body>
  <div class="chat-container">
    <h2>ChatGPT Clone</h2>
    <div id="chat" class="chat-box"></div>
    <input id="userInput" type="text" placeholder="Ask me something..." onkeydown="if(event.key==='Enter') sendMessage()">
    <button onclick="sendMessage()">Send</button>
  </div>

  <script>
    async function sendMessage() {
      const input = document.getElementById("userInput");
      const message = input.value.trim();
      if (!message) return;
      const chat = document.getElementById("chat");
      chat.innerHTML += `<div class="user"><b>You:</b> ${message}</div>`;
      input.value = "";

      const res = await fetch("/ask", {
        method: "POST",
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message })
      });
      const data = await res.json();
      chat.innerHTML += `<div class="bot"><b>Bot:</b> ${data.reply}</div>`;
      chat.scrollTop = chat.scrollHeight;
    }
  </script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML_PAGE)

@app.route("/ask", methods=["POST"])
def ask():
    user_message = request.json.get("message")
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": user_message}
            ]
        )
        reply = response.choices[0].message["content"].strip()
        return jsonify({"reply": reply})
    except Exception as e:
        return jsonify({"reply": f"Error: {str(e)}"})

if __name__ == "__main__":
    app.run(debug=True)
