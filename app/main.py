from flask import Flask, request, jsonify
from app.agent import animal_agent

app = Flask(__name__)

@app.route("/")
def home():
    return "MCP Animal Agent is running successfully!"

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()

    if not data or "query" not in data:
        return jsonify({"error": "Query is required"}), 400

    query = data["query"]
    result = animal_agent(query)

    return jsonify({"response": result})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)