from flask import Flask, request
import hashlib

app = Flask(__name__)
SECRET = "MY_SECRET_KEY"

@app.route("/yoomoney_callback", methods=["POST"])
def callback():
    data = request.form
    check_string = "&".join([
        data.get("notification_type", ""),
        data.get("operation_id", ""),
        data.get("amount", ""),
        data.get("currency", ""),
        data.get("datetime", ""),
        data.get("sender", ""),
        data.get("codepro", ""),
        SECRET,
        data.get("label", "")
    ])
    if hashlib.sha1(check_string.encode()).hexdigest() != data.get("sha1_hash"):
        return "bad signature", 400
    print("Поступил платёж:", data)
    return "OK"