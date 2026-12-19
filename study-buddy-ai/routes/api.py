from flask import Blueprint, jsonify, request
from services.study_service import (
    get_answer, get_summary, get_quiz, get_solution, create_study_plan
)

api = Blueprint("api", __name__)

def read_payload():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return None, (jsonify({"error": "Send a valid JSON object."}), 400)
    return data, None

def required_text(data, key, label, max_length=12000):
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Please enter {label}.")
    value = value.strip()
    if len(value) > max_length:
        raise ValueError(f"{label.capitalize()} must be {max_length:,} characters or fewer.")
    return value

def run_text_endpoint(key, label, service, response_key, max_length=12000):
    data, error = read_payload()
    if error:
        return error
    try:
        value = required_text(data, key, label, max_length)
        return jsonify({response_key: service(value)})
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    except Exception:
        api.logger.exception("StudyBuddy request failed: %s", response_key)
        return jsonify({"error": "The request could not be completed. Please try again."}), 502

@api.post("/ask")
def ask():
    return run_text_endpoint("question", "a question", get_answer, "answer", 5000)

@api.post("/summarize")
def summarize():
    return run_text_endpoint("notes", "your notes", get_summary, "summary", 20000)

@api.post("/quiz")
def quiz():
    return run_text_endpoint("topic", "a topic", get_quiz, "quiz", 300)

@api.post("/solve")
def solve():
    return run_text_endpoint("question", "your doubt", get_solution, "solution", 5000)

@api.post("/plan")
def plan():
    data, error = read_payload()
    if error:
        return error
    subjects = data.get("subjects")
    if not isinstance(subjects, list):
        return jsonify({"error": "Subjects must be provided as a list."}), 400
    try:
        hours = float(data.get("hours", 0))
        result = create_study_plan(subjects, hours)
        return jsonify({"plan": result})
    except (ValueError, TypeError) as exc:
        return jsonify({"error": str(exc) or "Enter valid study hours."}), 400
