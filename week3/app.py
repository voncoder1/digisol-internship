from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Digisol Backend</title>
        <style>
            body {
                background: #101a35;
                color: white;
                font-family: Arial;
                text-align: center;
                padding: 100px 20px;
            }
            h1 { color: #64a5ff; }
        </style>
    </head>
    <body>
        <h1>Welcome to Digisol Backend!</h1>
        <h2>Flask Application Running</h2>
        <p>This application is running on port 5000.</p>
        <p>Nginx will act as its reverse proxy.</p>
    </body>
    </html>
    """

@app.route("/info")
def info():
    return jsonify({
        "application": "Digisol Flask Backend",
        "backend_port": 5000,
        "host": request.headers.get("Host"),
        "real_ip": request.headers.get("X-Real-IP"),
        "forwarded_for": request.headers.get("X-Forwarded-For")
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)


