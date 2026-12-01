from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

VERIFY_TOKEN = os.getenv("VERIFY_TOKEN", "nanas-ai-123")
WHATSAPP_TOKEN = os.getenv("WHATSAPP_TOKEN")
PHONE_NUMBER_ID = os.getenv("PHONE_NUMBER_ID")

def send_message(to, text):
    url = f"https://graph.facebook.com/v18.0/{PHONE_NUMBER_ID}/messages"
    headers = {"Authorization": f"Bearer {WHATSAPP_TOKEN}", "Content-Type": "application/json"}
    data = {"messaging_product": "whatsapp", "to": to, "type": "text", "text": {"body": text}}
    requests.post(url, headers=headers, json=data)

@app.route("/webhook", methods=["GET"])
def verify():
    if request.args.get("hub.verify_token") == VERIFY_TOKEN:
        return request.args.get("hub.challenge")
    return "Invalid", 403

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    try:
        msg = data["entry"][0]["changes"][0]["value"]["messages"][0]
        sender = msg["from"]
        text = msg["text"]["body"].lower().strip()

        if "hi" in text or "hello" in text or "join" in text:
            reply = "Welcome to the Networking + Study Group! 🔥\nI'm Nana's AI, your assistant.\n\nPlease tell me:\n1. Your name\n2. What you want to study\n\nWe study every evening from 7:00 PM to 9:30 PM. Are you ready to be serious?"
        elif "rules" in text:
            reply = "Our Rules:\n1. Join evening study 7pm - 9:30pm\n2. Be active and respectful\n3. No spamming during study\nIf you are not active, you will be removed."
        elif "time" in text or "class" in text or "study" in text:
            reply = "Class starts at 7:00 PM and ends at 9:30 PM every evening. Please be on time and come prepared."
        elif "admin" in text or "help" in text or "human" in text:
            reply = "The admin is not available right now. I have noted your message. He will reply soon. Meanwhile type RULES or TIME."
        else:
            reply = "I'm Nana's AI. I can help you with:\nType RULES for rules\nType TIME for class time\nType ADMIN to reach admin"
        
        send_message(sender, reply)
    except Exception as e:
        print(e)
    return jsonify({"status": "ok"}), 200

if __name__ == "__main__":
    app.run(port=5000)
