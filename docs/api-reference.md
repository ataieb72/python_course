# Python Crash Course Web App — API Reference

> Auto-generated from Technical Design. Live docs also at `http://localhost:8000/docs` when backend runs.

## Base URL

`http://localhost:8000/api/v1`

## Content

| Method | Path | Description |
|--------|------|-------------|
| GET | `/course` | Full course tree with completion flags |
| GET | `/chapters/{chapter_id}` | Chapter prose and sections |
| GET | `/exercises/{exercise_id}` | Exercise prompt, starter code, saved code |
| GET | `/exercises/{exercise_id}/navigation` | Previous/next exercise IDs |

## Execution

| Method | Path | Description |
|--------|------|-------------|
| POST | `/execute/run` | Run code, return stdout/stderr |
| POST | `/execute/check` | Run code and grade against exercise tests |

### POST `/execute/run`

**Request:**
```json
{
  "code": "print('Hello, World!')",
  "exercise_id": "2-1",
  "stdin": ""
}
```

**Response (200):**
```json
{
  "stdout": "Hello, World!\n",
  "stderr": "",
  "exit_code": 0,
  "duration_ms": 42,
  "timed_out": false
}
```

**Errors:** `404` exercise not found, `408` execution timeout (5s limit), `400` missing stdin for input exercises.

### POST `/execute/check`

**Request:**
```json
{
  "code": "message = 'Hello Python world!'\nprint(message)",
  "exercise_id": "1-2"
}
```

**Response (pass):**
```json
{
  "passed": true,
  "stdout": "Hello Python world!\n",
  "stderr": "",
  "exit_code": 0,
  "duration_ms": 38,
  "timed_out": false,
  "feedback": "Correct! Hello Python world!",
  "tests_run": 1,
  "tests_passed": 1
}
```

**Response (fail):** `passed: false` with `feedback`, optional `expected`, `actual`, and `hint`. Marks exercise complete in SQLite on pass; increments `attempt_count` on every check.

## Progress

| Method | Path | Description |
|--------|------|-------------|
| GET | `/progress` | Overall and per-chapter stats |
| GET | `/progress/last` | Last visited exercise |
| PUT | `/exercises/{exercise_id}/code` | Auto-save code draft |
| POST | `/exercises/{exercise_id}/complete` | Mark exercise complete |

See `docs/technical-design.md` §2 for request/response schemas.