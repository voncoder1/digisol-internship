from flask import Flask
import os

app = Flask(__name__)

SERVER_NAME = os.environ.get("SERVER_NAME", "Unknown Backend")

@app.route("/")
def home():
    return f"Hello! You are connected to {SERVER_NAME}"

@app.route("/health")
def health():
    return {
        "status": "healthy",
        "server": SERVER_NAME
    }

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5001))
    app.run(host="127.0.0.1", port=port)
