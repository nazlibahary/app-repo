from flask import Flask, jsonify
app = Flask(__name__)
VERSION = "1.0.0"


@app.route("/")
def home():
    return jsonify(message="CI/CD ve GitOps projesi", version=VERSION)


@app.route("/health")
def health():
    return jsonify(status="ok")
