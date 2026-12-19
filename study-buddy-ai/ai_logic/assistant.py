import logging
import os
from google import genai

logger = logging.getLogger(__name__)

def generate_response(prompt):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("AI is not configured. Add GEMINI_API_KEY to your .env file.")
    client = genai.Client(api_key=api_key)
    model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    try:
        response = client.models.generate_content(model=model, contents=prompt)
        answer = getattr(response, "text", None)
        if not answer:
            raise RuntimeError("The AI service returned an empty response.")
        return answer.strip()
    except Exception:
        logger.exception("Gemini generation failed")
        raise RuntimeError("The AI service is temporarily unavailable. Check your API key, model name, and connection.")

def ask_question(question):
    return generate_response(f"""You are StudyBuddy, a reliable academic tutor.
Explain the student's question in simple, accurate language. Structure the answer with
a clear definition, step-by-step explanation when useful, a practical example, and a
short recap. Do not invent facts. If the question is ambiguous, state the assumption.

Question: {question}""")

def summarize_notes(notes):
    return generate_response(f"""Act as an academic note-taking assistant.
Summarize the notes without losing important facts, definitions, formulas, or caveats.
Use a title, key concepts, concise bullet points, and a short revision recap.
Do not add unsupported information.

Notes:
{notes}""")

def generate_quiz(topic):
    return generate_response(f"""Create a useful practice quiz about: {topic}
Generate exactly 5 multiple-choice questions at beginner-to-intermediate level.
Each question must have four options labelled A-D, one clearly identified correct
answer, and a brief explanation. Keep the formatting easy to read. Avoid ambiguous
questions and ensure the answer is factually correct.""")

def solve_doubt(question):
    return generate_response(f"""You are a patient academic doubt-solving tutor.
Explain the following doubt in simple English. Start with the core concept, then
show the reasoning step by step, include a small example where relevant, point out
a common mistake if useful, and finish with a one-sentence takeaway.
Do not pretend certainty when the question lacks context.

Student doubt: {question}""")
