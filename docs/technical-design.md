# Python Crash Course Web App — Technical Design Document

## 1. System Architecture

### 1.1 Overview

Local-first monorepo with a Python backend (code execution + grading) and a React frontend (UI + editor). Course content lives as structured JSON files extracted from the owned PDF. User progress and saved code live in SQLite.

```
┌─────────────────────────────────────────────────────────────────┐
│                        Browser (React SPA)                       │
│  ┌──────────┐  ┌──────────────┐  ┌───────────┐  ┌───────────┐ │
│  │ Sidebar  │  │ Instructions │  │  Monaco   │  │  Output   │ │
│  │ Navigator│  │   Panel      │  │  Editor   │  │  Panel    │ │
│  └────┬─────┘  └──────┬───────┘  └─────┬─────┘  └─────┬─────┘ │
│       └───────────────┴────────────────┴──────────────┘       │
│                              │ HTTP (REST)                       │
└──────────────────────────────┼──────────────────────────────────┘
                               ▼
┌─────────────────────────────────────────────────────────────────┐
│                    FastAPI Backend (Python 3.13)                 │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐  ┌───────────┐ │
│  │  Content   │  │ Execution  │  │  Grading   │  │ Progress  │ │
│  │  Router    │  │  Service   │  │  Service   │  │  Service  │ │
│  └─────┬──────┘  └─────┬──────┘  └─────┬──────┘  └─────┬─────┘ │
│        │               │               │               │        │
│        ▼               ▼               ▼               ▼        │
│  ┌──────────┐   ┌────────────┐   ┌──────────┐   ┌───────────┐  │
│  │ content/ │   │ subprocess │   │ graders/ │   │ SQLite DB │  │
│  │  *.json  │   │  sandbox   │   │  *.py    │   │ app.db    │  │
│  └──────────┘   └────────────┘   └──────────┘   └───────────┘  │
└─────────────────────────────────────────────────────────────────┘
                               ▲
                               │ one-time / batch
┌─────────────────────────────────────────────────────────────────┐
│              PDF Extractor CLI (offline pipeline)                │
│  pythoncrashcourse.pdf  →  content/parts.json + chapter JSON     │
└─────────────────────────────────────────────────────────────────┘
```

### 1.2 Components

| Component | Responsibility | Tech |
|-----------|----------------|------|
| **Frontend SPA** | UI, routing, editor, API calls | React 19, Vite, TypeScript, Monaco Editor, TanStack Query |
| **API Server** | REST endpoints, CORS, static file serving in dev | FastAPI, Uvicorn |
| **Content Store** | Course tree, chapter text, exercise prompts | JSON files in `content/` |
| **Execution Service** | Run user Python safely, capture stdout/stderr | `subprocess` + temp files |
| **Grading Service** | Load per-exercise grader, return pass/fail + feedback | Python test modules in `graders/` |
| **Progress Service** | Save code drafts, completion status, last position | SQLite via SQLAlchemy |
| **PDF Extractor** | Parse owned PDF → structured content JSON | `pypdf` CLI script (offline) |

### 1.3 Repository layout

```
Python Course/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI entry
│   │   ├── routers/
│   │   │   ├── content.py       # Course tree, chapters, exercises
│   │   │   ├── execute.py       # Run + check endpoints
│   │   │   └── progress.py      # Save/load progress
│   │   ├── services/
│   │   │   ├── executor.py      # Sandbox runner
│   │   │   ├── grader.py        # Grading orchestration
│   │   │   └── content_loader.py
│   │   ├── models/              # SQLAlchemy models
│   │   └── schemas/             # Pydantic request/response
│   ├── graders/                 # Per-exercise test logic
│   │   └── ch02/
│   │       └── ex_2_1.py
│   └── tests/
├── frontend/
│   ├── src/
│   │   ├── pages/               # Home, Exercise, Chapter, Progress
│   │   ├── components/          # Editor, Sidebar, OutputPanel, etc.
│   │   ├── api/                 # Typed API client
│   │   └── hooks/               # useExercise, useProgress, etc.
│   └── package.json
├── content/
│   ├── course.json              # Full tree (parts, chapters, exercises)
│   ├── chapters/
│   │   ├── ch01.json            # Chapter text + sections
│   │   └── ch02.json
│   └── exercises/
│       ├── 1-1.json             # Prompt, starter code, grader ref
│       └── 2-1.json
├── scripts/
│   ├── extract_pdf.py           # PDF → content JSON
│   └── session-bootstrap.ps1
├── data/
│   └── app.db                   # SQLite (gitignored)
└── pythoncrashcourse.pdf
```

### 1.4 Communication

| From → To | Protocol | Notes |
|-----------|----------|-------|
| Browser → API | HTTP REST JSON | `localhost:8000` in dev |
| API → SQLite | SQLAlchemy | File-based, single user |
| API → Python runner | `subprocess` | Fresh process per run |
| Extractor → content/ | File write | Run manually when PDF updated |

### 1.5 Deployment model (MVP)

**Local dev:**
```bash
# Terminal 1
cd backend && uvicorn app.main:app --reload --port 8000

# Terminal 2
cd frontend && npm run dev   # proxies /api → :8000
```

Single `scripts/start.ps1` wrapper for Windows launches both.

---

## 2. API Design

### 2.1 Conventions

| Rule | Value |
|------|-------|
| Base URL | `http://localhost:8000/api/v1` |
| Format | JSON |
| Auth | None (local single-user MVP) |
| Errors | RFC 7807 Problem Details |
| Versioning | URL prefix `/api/v1` |

### 2.2 Error format

```json
{
  "type": "https://api.python-course.local/errors/execution-timeout",
  "title": "Execution Timeout",
  "status": 408,
  "detail": "Code exceeded the 5 second limit.",
  "instance": "/api/v1/execute/run"
}
```

| Status | When |
|--------|------|
| 400 | Invalid request body |
| 404 | Exercise or chapter not found |
| 408 | Execution timeout |
| 422 | Validation error |
| 500 | Internal server error |

### 2.3 Endpoints

#### Content

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/course` | Full course tree with completion flags |
| `GET` | `/chapters/{chapter_id}` | Chapter content (sections, prose) |
| `GET` | `/exercises/{exercise_id}` | Exercise prompt, starter code, metadata |
| `GET` | `/exercises/{exercise_id}/navigation` | Previous/next exercise IDs |

**`GET /course` response:**
```json
{
  "parts": [
    {
      "id": "part-1",
      "title": "Basics",
      "chapters": [
        {
          "id": 1,
          "title": "Getting Started",
          "exercises": [
            {
              "id": "1-1",
              "title": "python.org",
              "completed": false
            }
          ],
          "completion_percent": 0
        }
      ]
    }
  ],
  "stats": {
    "total_exercises": 120,
    "completed": 0
  }
}
```

**`GET /exercises/{exercise_id}` response:**
```json
{
  "id": "2-1",
  "chapter_id": 2,
  "chapter_title": "Variables and Simple Data Types",
  "title": "Message",
  "prompt_md": "Store a message in a variable and print it...",
  "starter_code": "# Write your code here\n",
  "saved_code": "message = \"Hello\"\nprint(message)",
  "requires_input": false,
  "completed": true,
  "last_run_at": "2026-06-07T16:00:00Z"
}
```

#### Execution

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/execute/run` | Execute code, return output (no grading) |
| `POST` | `/execute/check` | Execute + grade against exercise tests |

**`POST /execute/run` request:**
```json
{
  "code": "print('Hello, World!')",
  "exercise_id": "1-2",
  "stdin": ""
}
```

**`POST /execute/run` response:**
```json
{
  "stdout": "Hello, World!\n",
  "stderr": "",
  "exit_code": 0,
  "duration_ms": 42,
  "timed_out": false
}
```

**`POST /execute/check` request:**
```json
{
  "code": "message = 'Hello'\nprint(message)",
  "exercise_id": "2-1"
}
```

**`POST /execute/check` response (pass):**
```json
{
  "passed": true,
  "stdout": "Hello\n",
  "stderr": "",
  "exit_code": 0,
  "duration_ms": 38,
  "feedback": "Correct! Your output matches the expected result.",
  "tests_run": 2,
  "tests_passed": 2
}
```

**`POST /execute/check` response (fail):**
```json
{
  "passed": false,
  "stdout": "Hi\n",
  "stderr": "",
  "exit_code": 0,
  "duration_ms": 35,
  "feedback": "Expected output to contain 'Hello' but got 'Hi'.",
  "expected": "Hello\n",
  "actual": "Hi\n",
  "tests_run": 2,
  "tests_passed": 1,
  "hint": "Check the string stored in your message variable."
}
```

#### Progress

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/progress` | Overall + per-chapter stats |
| `GET` | `/progress/last` | Last visited exercise |
| `PUT` | `/exercises/{exercise_id}/code` | Auto-save code draft |
| `POST` | `/exercises/{exercise_id}/complete` | Mark complete (called by check on pass) |

**`GET /progress/last` response:**
```json
{
  "exercise_id": "4-3",
  "title": "Counting to Twenty",
  "chapter_id": 4,
  "visited_at": "2026-06-07T15:30:00Z"
}
```

### 2.4 Pagination

Not required for MVP. Course tree returned in full (~120 exercises). If content grows, add `?part=1` filter.

---

## 3. Data Model

### 3.1 Content model (JSON files — read-only at runtime)

```
Course
 └── Part (id, title, order)
      └── Chapter (id, title, order, sections[])
           ├── Section (id, title, type: "reading" | "exercise", body_md)
           └── Exercise ref (id, title, order)
```

**`content/exercises/{id}.json` schema:**
```json
{
  "id": "2-1",
  "chapter_id": 2,
  "title": "Message",
  "prompt_md": "...",
  "starter_code": "",
  "grader": {
    "type": "module",
    "path": "graders/ch02/ex_2_1.py"
  },
  "hints": ["Store a string in a variable.", "Use print() to display it."],
  "pdf_page": 25
}
```

### 3.2 Grader types

| Type | How it works | Example use |
|------|--------------|-------------|
| `output_equals` | stdout must match exactly (normalized whitespace) | `print("Hello")` |
| `output_contains` | stdout must contain substring(s) | Variable name exercises |
| `output_regex` | stdout matches regex pattern | Number output exercises |
| `module` | Custom Python test file with `grade(stdout, stderr, code)` | Complex logic |
| `unittest` | Wraps `unittest` test class | Chapter 11 style |

**Example grader module (`graders/ch02/ex_2_1.py`):**
```python
def grade(stdout: str, stderr: str, code: str) -> dict:
    if stderr:
        return {"passed": False, "feedback": f"Error: {stderr.strip()}"}
    if "Hello" in stdout or "hello" in stdout.lower():
        return {"passed": True, "feedback": "Correct!"}
    return {
        "passed": False,
        "feedback": "Your program should print a message.",
        "hint": "Assign a string to a variable, then print it.",
    }
```

### 3.3 SQLite schema (runtime — read/write)

```sql
-- Single implicit user for MVP (user_id = 1)

CREATE TABLE exercise_progress (
    exercise_id   TEXT PRIMARY KEY,       -- e.g. "2-1"
    saved_code    TEXT NOT NULL DEFAULT '',
    completed     BOOLEAN NOT NULL DEFAULT 0,
    completed_at  TIMESTAMP,
    last_visited  TIMESTAMP NOT NULL,
    attempt_count INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE run_history (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    exercise_id   TEXT NOT NULL,
    code          TEXT NOT NULL,
    passed        BOOLEAN,
    stdout        TEXT,
    stderr        TEXT,
    created_at    TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE app_state (
    key           TEXT PRIMARY KEY,
    value         TEXT NOT NULL
);
-- app_state: { "last_exercise_id": "4-3" }
```

### 3.4 Entity relationships

```
Exercise (JSON)  ──1:1──▶  ExerciseProgress (SQLite)
                ──1:N──▶  RunHistory (SQLite)

Chapter (JSON)   ──1:N──▶  Exercise (JSON)
Part (JSON)      ──1:N──▶  Chapter (JSON)
```

---

## 4. Authentication & Authorization

**MVP: Not applicable.** Single user, local machine, no login.

**Post-MVP (if deployed):**
- Optional local profile (name only, no password)
- Or OAuth (Google) for multi-device sync
- All API routes behind session token
- Code execution rate-limited per user

---

## 5. External Integrations

| Integration | MVP | Post-MVP | Notes |
|-------------|-----|----------|-------|
| **Owned PDF** | ✅ Extract via `pypdf` | Re-run on update | Offline pipeline, not runtime |
| **System Python** | ✅ `subprocess` to `python` | Same | Uses installed Python 3.13 |
| **Monaco Editor** | ✅ npm package | Same | Bundled in frontend |
| **Pygame** | ❌ | Part II | Requires display; special runner |
| **matplotlib** | ❌ | Part II | Capture PNG output, serve to frontend |
| **Django** | ❌ | Part II | Link to external local project |

### 5.1 PDF extraction pipeline

```
pythoncrashcourse.pdf
        │
        ▼
scripts/extract_pdf.py
        │
        ├── content/course.json        (tree structure)
        ├── content/chapters/ch{N}.json (prose per chapter)
        └── content/exercises/{id}.json (prompts per exercise)
        │
        ▼
Manual review / cleanup (JSON editor)
```

Extraction heuristics:
- Detect `Exercise {N}-{M}:` headers
- Detect `Chapter {N}:` boundaries
- Strip PDF artifacts (running headers, page numbers)
- Store `pdf_page` reference for manual verification

### 5.2 Stdin simulation

Exercises using `input()` declare `stdin_lines` in exercise JSON:

```json
{
  "id": "7-4",
  "requires_input": true,
  "stdin_lines": ["10", "20"]
}
```

Executor pipes lines to subprocess stdin before closing.

---

## 6. Non-Functional Requirements

### 6.1 Performance

| Metric | Target |
|--------|--------|
| Page load (exercise) | < 500ms |
| API response (content) | < 100ms |
| Code execution (simple) | < 1s |
| Code execution timeout | 5s hard kill |
| Auto-save debounce | 500ms after last keystroke |

### 6.2 Security (code sandbox)

MVP sandbox is **not** a true security boundary — it's a learning tool on a trusted local machine. Measures:

| Measure | Implementation |
|---------|----------------|
| Timeout | `subprocess.run(timeout=5)` |
| Process isolation | New process per run, killed after |
| Temp directory | Code written to `tempfile.TemporaryDirectory`, deleted after |
| No network | Optional: run with env `PYTHONPATH` restricted (post-MVP) |
| Import blocklist | Reject code containing `os.system`, `subprocess`, `shutil.rmtree` (warning, not hard block for MVP) |
| Resource limit | Timeout sufficient for MVP; add `resource` module limits post-MVP |

### 6.3 Reliability

- SQLite WAL mode for concurrent reads
- Auto-save on editor change (debounced PUT)
- Failed save → retry 3x, toast error
- Execution failures always return structured JSON (never hang)

### 6.4 Portability

| Platform | Support |
|----------|---------|
| Windows 10/11 | Primary (Ahmed) |
| macOS / Linux | Should work (bash bootstrap script exists) |
| Browser | Chrome, Edge, Firefox (latest) |

### 6.5 Maintainability

- Content (JSON) decoupled from code — add exercises without redeploying backend logic
- Graders are plain Python files — easy to write per exercise
- Typed API client generated from OpenAPI (FastAPI auto-docs at `/docs`)

---

## 7. Cross-Cutting Concerns

### 7.1 Error handling

| Layer | Strategy |
|-------|----------|
| Frontend | TanStack Query error boundaries; toast for API errors |
| API | Try/except → Problem Details JSON; log stack trace server-side |
| Executor | Catch `TimeoutExpired`, `SyntaxError` (pre-check via `compile()`), return in response |
| Grader | Grader exceptions → `passed: false`, feedback: "Grader error — contact admin" |

### 7.2 Logging

```python
# backend: structlog or stdlib logging
# INFO:  exercise check pass/fail, execution duration
# WARN:  timeout, grader exception
# ERROR: unhandled API exception
# Log file: data/app.log (rotating, 5MB × 3)
```

No PII. Code logged only in `run_history` table (local).

### 7.3 Configuration

```python
# backend/app/config.py
class Settings:
    database_url: str = "sqlite:///data/app.db"
    python_executable: str = "python"      # or sys.executable
    execution_timeout_sec: int = 5
    content_dir: Path = Path("content")
    graders_dir: Path = Path("graders")
    cors_origins: list[str] = ["http://localhost:5173"]
```

Environment overrides via `.env` file (optional).

### 7.4 Caching

| Data | Cache |
|------|-------|
| Course tree JSON | In-memory on startup (invalidate on file change in dev) |
| Chapter content | In-memory LRU (max 20 chapters) |
| Exercise prompts | Loaded per request (small files) |
| Progress | No cache — always fresh from SQLite |

### 7.5 Testing strategy

| Layer | Tool | Coverage target |
|-------|------|-----------------|
| Backend unit | pytest | Executor, grader, content loader |
| Backend API | pytest + httpx | All endpoints |
| Graders | pytest | One test per grader module |
| Frontend unit | Vitest | Hooks, API client, utils |
| E2E | Playwright (post-MVP) | Run → Check flow |

### 7.6 MVP build order

```
Phase 1 — Skeleton
  ├── FastAPI hello + course.json (hardcoded Ch 1–2)
  ├── React shell + sidebar + routing
  └── Monaco editor (no execution yet)

Phase 2 — Execution
  ├── POST /execute/run
  ├── Output panel
  └── Auto-save code

Phase 3 — Grading
  ├── Grader modules for Ch 1–2 exercises
  ├── POST /execute/check
  └── Completion tracking + sidebar checkmarks

Phase 4 — Content pipeline
  ├── PDF extractor script
  ├── Chapter reader page
  └── Progress dashboard

Phase 5 — Scale content
  └── Extract + grade Ch 3–11
```