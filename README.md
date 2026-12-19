<<<<<<< HEAD
# StudyBuddy AI

A clean, responsive AI-powered learning companion built with Flask, Google Gemini,
HTML, CSS, and vanilla JavaScript.

## Features
- **AI Study Assistant** — clear explanations and examples for academic questions.
- **Notes Summarizer** — structured revision notes while retaining key information.
- **Quiz Generator** — five multiple-choice questions with answers and explanations.
- **Study Planner** — distributes available study time across unique subjects.
- **Doubt Solver** — step-by-step concept explanations.
- **Health endpoint** — `GET /api/health` for basic deployment checks.

## Project structure
```text
study-buddy-ai/
├── ai_logic/
│   ├── __init__.py
│   └── assistant.py
├── routes/
│   ├── __init__.py
│   └── api.py
├── services/
│   ├── __init__.py
│   └── study_service.py
├── static/
│   ├── css/style.css
│   └── js/app.js
├── templates/index.html
├── .env.example
├── .gitignore
├── app.py
└── requirements.txt
```

## Run locally (Windows)
1. Install Python 3.10 or later.
2. Open a terminal in this folder.
3. Create and activate a virtual environment:
   ```powershell
   py -m venv .venv
   .venv\Scripts\activate
   ```
4. Install packages:
   ```powershell
   python -m pip install -r requirements.txt
   ```
5. Copy `.env.example` to `.env` and add your Gemini API key:
   ```powershell
   Copy-Item .env.example .env
   ```
6. Start the app:
   ```powershell
   python app.py
   ```
7. Visit `http://127.0.0.1:5000`.

## Configuration
- `GEMINI_API_KEY` — required for AI-powered features.
- `GEMINI_MODEL` — model identifier; defaults to `gemini-2.5-flash`.
- `FLASK_DEBUG` — set to `1` only for local development.
- `PORT` — server port (default `5000`).

Never commit `.env` or expose your API key in frontend JavaScript.

## API
All endpoints accept JSON and return JSON.

| Method | Endpoint | Request body |
|---|---|---|
| POST | `/api/ask` | `{"question":"Explain photosynthesis"}` |
| POST | `/api/summarize` | `{"notes":"Paste notes..."}` |
| POST | `/api/quiz` | `{"topic":"Operating systems"}` |
| POST | `/api/solve` | `{"question":"What is deadlock?"}` |
| POST | `/api/plan` | `{"subjects":["DBMS","Python"],"hours":2}` |
| GET | `/api/health` | — |

## Production notes
For a production deployment, use HTTPS, a production WSGI server (such as Gunicorn),
a managed secret store, request rate limiting, and monitoring. Do not enable Flask
debug mode in production. AI-generated content should be checked against trusted
course material.
=======
# agentic-ai-ise-project
Agentic AI-based project developed by Information Science and Engineering (ISE) students as part of a college academic project.
>>>>>>> 6675bc32ef341883a76e696d8fd983fc6bf9ce62
