from flask import Flask, request, jsonify
import os

app = Flask(__name__)
notes = []

@app.route("/notes", methods=["GET", "POST"])
def handle_notes():
    if request.method == "POST":
        note = request.json.get("note")
        notes.append(note)
        return jsonify({"message": "Note added"}), 201
    return jsonify(notes)

@app.route("/healthz")
def healthz():
    return "OK", 200

@app.route("/readyz")
def readyz():
    return "Ready", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
