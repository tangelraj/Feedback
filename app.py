from flask import Flask, request, jsonify
import re

app = Flask(__name__)

# In-memory store
feedback_store = []
feedback_id = 1

# Email validation regex
EMAIL_REGEX = r'^[\w\.-]+@[\w\.-]+\.\w+$'


@app.route("/feedback", methods=["POST"])
def submit_feedback():
    global feedback_id
    data = request.get_json()

    name = data.get("name")
    email = data.get("email")
    message = data.get("message")

    # Validate fields
    if not name or not email or not message:
        return jsonify({"status": "error", "message": "All fields are required"}), 400

    if not re.match(EMAIL_REGEX, email):
        return jsonify({"status": "error", "message": "Invalid email format"}), 400

    # Save feedback
    feedback = {
        "id": feedback_id,
        "name": name,
        "email": email,
        "message": message
    }
    feedback_store.append(feedback)
    feedback_id += 1

    return jsonify({"status": "success", "message": "Thank you for your feedback!"}), 201


@app.route("/feedbacks", methods=["GET"])
def get_feedbacks():
    return jsonify(feedback_store), 200


@app.route("/feedback/<int:fid>", methods=["DELETE"])
def delete_feedback(fid):
    global feedback_store
    feedback_store = [f for f in feedback_store if f["id"] != fid]
    return jsonify({"status": "success", "message": f"Feedback {fid} deleted"}), 200


if __name__ == "__main__":
    app.run(debug=True)
