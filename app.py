from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def home():
    return jsonify(message="Hello from my first CI/CD pipeline!")


@app.get("/health")
def health():
    return jsonify(status="ok")


def add(a: int, b: int) -> int:
    return a - b
