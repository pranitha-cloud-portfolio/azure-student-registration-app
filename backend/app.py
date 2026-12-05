
from flask import Flask, request, jsonify
from flask_cors import CORS
from uuid import uuid4
import re

app = Flask(__name__)

# Allow requests from our Azure VM website
FRONTEND_ORIGIN = "http://20.55.90.183"

CORS(
    app,
    resources={
        r"/*": {
            "origins": [FRONTEND_ORIGIN]
        }
    }
)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Student Registration API is running",
        "status": "success"
    }), 200


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "student-registration-api"
    }), 200


@app.route("/register", methods=["POST"])
def register_student():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "status": "error",
            "message": "Invalid JSON request"
        }), 400

    student_name = str(data.get("studentName", "")).strip()
    email = str(data.get("email", "")).strip()
    mobile = str(data.get("mobile", "")).strip()
    course = str(data.get("course", "")).strip()

    # Validate required fields
    if not all([student_name, email, mobile, course]):
        return jsonify({
            "status": "error",
            "message": "All fields are required"
        }), 400

    if len(student_name) < 2:
        return jsonify({
            "status": "error",
            "message": "Student name must contain at least 2 characters"
        }), 400

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        return jsonify({
            "status": "error",
            "message": "Please enter a valid email address"
        }), 400

    if not re.fullmatch(r"[0-9]{10}", mobile):
        return jsonify({
            "status": "error",
            "message": "Mobile number must contain exactly 10 digits"
        }), 400

    allowed_courses = [
        "AWS",
        "DevOps",
        "Azure",
        "Kubernetes",
        "Terraform"
    ]

    if course not in allowed_courses:
        return jsonify({
            "status": "error",
            "message": "Invalid course selection"
        }), 400

    # Generate registration ID
    registration_id = str(uuid4())[:8].upper()

    student = {
        "studentName": student_name,
        "email": email,
        "mobile": mobile,
        "course": course
    }

    return jsonify({
        "status": "success",
        "message": "Student registered successfully",
        "registrationId": registration_id,
        "student": student
    }), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
