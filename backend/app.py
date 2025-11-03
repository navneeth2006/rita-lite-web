from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "").lower()

    if "hello" in user_message:
        reply = "Hey there! I'm RITA Web — your AI assistant 💫"
    elif "your name" in user_message:
        reply = "I'm RITA Lite Web Edition, nice to meet you!"
    elif "time" in user_message:
        from datetime import datetime
        reply = f"The current time is {datetime.now().strftime('%I:%M %p')}."
    else:
        reply = "Hmm... I'm still learning! Ask me something else 💡"

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
