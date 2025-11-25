from flask import Flask, request, render_template_string

app = Flask(__name__)

# --- Simple "knowledge base" (fake admin data) ---
FAQS = {
    "fees": "The last date to pay semester fees is the 10th of every month. Late payment has a 5% penalty.",
    "transcript": "To request a transcript, fill out the form on the student portal. Processing time is 5–7 working days.",
    "library": "The library is open from 9 AM to 8 PM on weekdays and 10 AM to 4 PM on Saturdays.",
}

# --- HTML page (frontend) ---
PAGE_HTML = """
<!doctype html>
<html>
<head>
    <title>Administrative Chatbot</title>
    <style>
        body { font-family: Arial, sans-serif; background:#f5f5f5; }
        .chat-container { width: 500px; margin: 40px auto; background: #fff;
                          padding: 16px; border-radius: 8px;
                          box-shadow: 0 2px 8px rgba(0,0,0,0.1); }
        #chat-box { height: 300px; border: 1px solid #ccc; padding: 8px;
                    overflow-y: auto; margin-bottom: 10px; background: #fafafa; }
        .msg-user { text-align: right; color: blue; margin: 4px 0; }
        .msg-bot { text-align: left; color: green; margin: 4px 0; }
        input[type=text] { width: 80%; padding: 8px; }
        button { padding: 8px 12px; }
    </style>
</head>
<body>
    <div class="chat-container">
        <h2>Administrative Chatbot (Local)</h2>
        <div id="chat-box">
            <div class="msg-bot">Bot: Hi! Ask me about fees, transcript, or library.</div>
        </div>
        <input type="text" id="user-input" placeholder="Type your question..." />
        <button onclick="sendMessage()">Send</button>
    </div>

    <script>
        async function sendMessage() {
            const input = document.getElementById("user-input");
            const text = input.value.trim();
            if (!text) return;

            const chatBox = document.getElementById("chat-box");
            chatBox.innerHTML += "<div class='msg-user'>You: " + text + "</div>";
            input.value = "";

            const res = await fetch("/chat", {
                method: "POST",
                headers: { "Content-Type": "application/x-www-form-urlencoded" },
                body: "message=" + encodeURIComponent(text)
            });
            const data = await res.json();

            chatBox.innerHTML += "<div class='msg-bot'>Bot: " + data.reply + "</div>";
            chatBox.scrollTop = chatBox.scrollHeight;
        }

        // Send message when pressing Enter key
        document.getElementById("user-input").addEventListener("keydown", function (e) {
            if (e.key === "Enter") {
                sendMessage();
            }
        });
    </script>
</body>
</html>
"""

# --- Simple "chatbot logic" ---
def get_bot_reply(user_message: str) -> str:
    msg = user_message.lower()

    if "fee" in msg:
        return FAQS["fees"]
    if "transcript" in msg:
        return FAQS["transcript"]
    if "library" in msg:
        return FAQS["library"]

    return "I'm not sure about that yet. Try asking about fees, transcript, or library."

# --- Routes ---
@app.route("/")
def index():
    return render_template_string(PAGE_HTML)

@app.route("/chat", methods=["POST"])
def chat():
    user_msg = request.form.get("message", "")
    reply = get_bot_reply(user_msg)
    return {"reply": reply}

if __name__ == "__main__":
    app.run(debug=True)
