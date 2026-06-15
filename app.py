from flask import Flask, request, jsonify

from classifier import classify_question

app = Flask(__name__)

@app.route("/classify", methods=["POST"])

def classify():

    data = request.json

    question = data.get("question")

    if not question:

        return jsonify({
            "error": "Question is required"
        }), 400

    difficulty = classify_question(question)

    return jsonify({
        "difficulty": difficulty
    })

if __name__ == "__main__":
    app.run(debug=True)