from flask import Flask
import datetime

app = Flask(__name__)

@app.route("/")
def home():
    now = datetime.datetime.now()
    return f"<h1>👋 أهلاً بك في موقعي!</h1><p>الوقت الآن: {now}</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
