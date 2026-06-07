# Python Crash Course Web App — Developer Guide

## Prerequisites

- Python 3.13+
- Node.js 20+ and npm
- pip

## Quick Start

```powershell
cd "C:\Users\ahmed\Desktop\Python Course"
.\scripts\start.ps1
```

Opens:
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API docs: http://localhost:8000/docs

## Backend Setup

```powershell
cd backend
pip install -r requirements.txt
python -m uvicorn app.main:app --reload --port 8000
```

Health check: http://localhost:8000/health

## Frontend Setup

```powershell
cd frontend
npm install
npm run dev
```

Dev server proxies `/api` → `http://localhost:8000`.

## Running Tests

```bash
# Backend (unit + API + E2E smoke)
cd backend
pytest

# Frontend
cd frontend
npm test

# Root placeholder tests
cd ..
pytest
```

### E2E smoke test (API happy path)

`backend/tests/e2e/test_happy_path.py` exercises the full loop without a browser:

1. `POST /execute/run` on exercise 2-1
2. `POST /execute/check` with wrong code (fail)
3. `POST /execute/check` with correct code (pass)
4. Verify exercise completion in `/exercises/2-1`, `/progress`, and `/course`

Manual browser checklist (minimum):

1. Start app with `.\scripts\start.ps1`
2. Open http://localhost:5173/exercise/2-1
3. Enter `message = "Hi"` and `print(message)`
4. Click **Run** — output shows `Hi`
5. Click **Check Answer** — green success banner, sidebar checkmark
6. Open **Progress** — completed count increases

## Project Structure

```
Python Course/
├── backend/          # FastAPI API server
│   ├── app/          # Application code
│   └── tests/        # Backend tests
├── frontend/         # React + Vite SPA
│   └── src/          # UI components and pages
├── content/          # Course JSON (chapters, exercises)
├── graders/          # Per-exercise grading logic (F6)
├── data/             # SQLite database (gitignored)
├── docs/             # Documentation and backlog
├── scripts/          # start.ps1, session-bootstrap, PDF extractor
└── pythoncrashcourse.pdf
```

## Session Bootstrap

```powershell
.\scripts\session-bootstrap.ps1
```

## PDF Content Extraction

Extract chapter prose and exercise prompts from the owned PDF:

```powershell
cd "C:\Users\ahmed\Desktop\Python Course"
python scripts/extract_pdf.py --chapters 1 2
```

This updates:

- `content/course.json` — chapter titles (all 20 chapters from the TOC)
- `content/chapters/chNN.json` — reading sections with `pdf_page` references
- `content/exercises/{id}.json` — `prompt_md` text (preserves graders and starter code)

Review extracted JSON for PDF artifacts (split words, odd spacing) before committing.
Re-run for additional chapters as graders and app features are ready.

## Adding an Exercise

1. Add entry to `content/course.json`
2. Create `content/exercises/{id}.json`
3. Add grader in `backend/graders/ch{NN}/ex_{id}.py`
4. Write grader tests in `backend/tests/graders/`