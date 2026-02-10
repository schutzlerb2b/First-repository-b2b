# CLAUDE.md

This file provides guidance to AI assistants (including Claude) working in this repository.

## Repository Overview

**Tea Personality Quiz** — a Flask web app that collects demographic and personality data through a step-by-step quiz, matches the user to their perfect tea type, and logs every submission to a Google Sheet.

- **Language:** Python 3
- **Framework:** Flask
- **License:** Unlicense (public domain)
- **Primary branch:** `main`

## Repository Structure

```
.
├── app.py               # Flask routes and question definitions
├── tea_matcher.py       # Scoring engine — maps answers to tea types
├── sheets.py            # Google Sheets integration (gspread)
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variable template
├── .gitignore
├── templates/
│   └── index.html       # Single-page Jinja2 template (quiz + result)
├── static/
│   ├── style.css        # Styling
│   └── script.js        # Multi-step form logic and fetch submission
├── CLAUDE.md            # AI assistant guidance (this file)
├── LICENSE              # Unlicense (public domain)
└── README.md            # Project introduction and setup guide
```

## Quick Start

```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # then fill in your values
python app.py               # runs on http://localhost:5000
```

## Key Commands

| Action | Command |
|--------|---------|
| Install deps | `pip install -r requirements.txt` |
| Run dev server | `python app.py` |
| Run with custom port | `PORT=8080 python app.py` |

## Architecture Notes

- **`app.py`** — defines the question list and two routes: `GET /` (serves the quiz) and `POST /submit` (scores answers, writes to Google Sheets, returns JSON).
- **`tea_matcher.py`** — pure scoring logic with no I/O. Each answer adds weighted points to tea candidates; the highest-scoring tea wins.
- **`sheets.py`** — writes a row per submission to Google Sheets via `gspread`. Fails gracefully if credentials or sheet ID are missing.
- **Frontend** — vanilla HTML/CSS/JS. The quiz is a single-page multi-step form that posts JSON to `/submit` and renders the result client-side.

## Google Sheets Setup

1. Create a Google Cloud project and enable the **Google Sheets API**.
2. Create a **Service Account** and download the credentials JSON.
3. Create a Google Sheet and share it (Editor) with the service account email.
4. Set `GOOGLE_SHEET_ID` and `GOOGLE_CREDENTIALS_PATH` (or `GOOGLE_CREDENTIALS_JSON`) in `.env`.

## Development Guidelines

### Git Workflow

- The default branch is `main`.
- Use feature branches for new work.
- Write clear, descriptive commit messages.

### Code Style

- Python: follow PEP 8.
- JavaScript: no framework — keep it vanilla.
- CSS: use CSS custom properties defined in `:root`.

## For AI Assistants

- Read relevant files before making changes.
- Keep changes minimal and focused on the task at hand.
- Do not add unnecessary abstractions, comments, or features beyond what is requested.
- Prefer editing existing files over creating new ones.
- Update this CLAUDE.md when significant architectural decisions are made.
- The tea scoring logic lives entirely in `tea_matcher.py` — add new teas or adjust weights there.
- Questions are defined in the `QUESTIONS` list in `app.py`.
