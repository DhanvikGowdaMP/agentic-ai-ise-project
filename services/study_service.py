from ai_logic.assistant import (
    ask_question, summarize_notes, generate_quiz, solve_doubt
)

def get_answer(question):
    return ask_question(question)

def get_summary(notes):
    return summarize_notes(notes)

def get_quiz(topic):
    return generate_quiz(topic)

def get_solution(question):
    return solve_doubt(question)

def create_study_plan(subjects, hours):
    clean = []
    for subject in subjects:
        if isinstance(subject, str) and subject.strip():
            name = subject.strip()
            if name not in clean:
                clean.append(name)
    if not clean:
        raise ValueError("Please enter at least one subject.")
    if not 0 < hours <= 24:
        raise ValueError("Study hours must be greater than 0 and no more than 24.")
    per_subject = round(hours / len(clean), 2)
    plan = [{"subject": subject, "hours": per_subject} for subject in clean]
    # Correct rounding drift in the final allocation.
    plan[-1]["hours"] = round(hours - sum(item["hours"] for item in plan[:-1]), 2)
    return plan
