# Python Course — Coding Standards

## Test-Driven Development (TDD) — MANDATORY

**Red-Green-Refactor cycle:**
1. **Red** — Write a failing test describing desired behavior
2. **Green** — Write minimum code to pass the test
3. **Refactor** — Clean up while keeping tests green

**What to test first:**
- Core lesson logic and exercise validators → unit tests
- CLI or interactive runners → integration tests
- Example scripts → smoke tests where behavior is deterministic

## Pre-Commit Verification — MANDATORY

Run before every commit:
1. **Tests** — `pytest` passes with zero failures
2. **Lint** — `ruff check .` when configured (zero warnings)
3. **Docs** — update relevant docs for scope or behavior changes

## Python Conventions

- **Python 3.13+** — use modern syntax where appropriate
- **Type hints** — on all public functions and methods
- **Docstrings** — Google style on modules, classes, and public functions
- **Naming** — `snake_case` for functions/variables, `PascalCase` for classes, `UPPER_SNAKE` for constants
- **Imports** — stdlib → third-party → local, one blank line between groups
- **Line length** — 88 characters (Black/Ruff default)

## Project Layout

```
Python Course/
├── src/                  # Course modules and exercise solutions
├── tests/                # pytest test suite
├── lessons/              # Lesson content (markdown, notebooks)
├── exercises/            # Student exercise stubs
├── docs/                 # Project documentation
└── scripts/              # Bootstrap and utility scripts
```

## File Organization

- One concept per module — keep files focused and under ~200 lines
- Lesson code lives in `src/` or `lessons/` depending on whether it's library code or instructional content
- Exercise solutions go in `src/`; student stubs stay in `exercises/`
- Tests mirror `src/` structure under `tests/`

## Error Handling

- Raise specific exceptions (`ValueError`, `TypeError`) with clear messages
- Never use bare `except:`
- Validate inputs at function boundaries
- Include helpful error messages for learners (educational context)

## Git Conventions

- **Branches**: `feature/F{n}-short-name`, `fix/issue-description`
- **Commits**: imperative mood — `Add lesson 3 exercises`, `Fix quiz scoring bug`
- **One task per commit** — match backlog task IDs when possible

## Security

- No hardcoded secrets or API keys
- Sanitize any user input in interactive exercises
- Keep dependencies minimal and pinned in `requirements.txt`