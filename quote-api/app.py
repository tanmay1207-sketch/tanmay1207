import json
import os
import random
from pathlib import Path

from flask import Flask, jsonify

app = Flask(__name__)

QUOTES = json.loads((Path(__file__).parent / "quotes.json").read_text())


@app.get("/")
def random_quote():
    return jsonify(random.choice(QUOTES))


@app.get("/health")
def health():
    return "OK"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8080")))
