# Project Instructions for Python Course

## Session Start

At the beginning of every new session:

1. **Run the bootstrap script**:
   ```powershell
   .\scripts\session-bootstrap.ps1
   ```
2. **Read these documents** (in order):
   | Priority | Document | Why |
   |----------|----------|-----|
   | 1 | `docs/backlog/README.md` | Project status dashboard |
   | 2 | `docs/prd.md` | What to build |
   | 3 | `docs/product-design.md` | How it looks |
   | 4 | `docs/technical-design.md` | How it works |
   | 5 | `docs/developer-guide.md` | Setup and contributing |

3. **Report status** — what's in progress, what's ready, any issues.

## Project Overview

An interactive web app companion for *Python Crash Course* (Eric Matthes). Transforms the owned PDF into a browsable course with an in-browser code editor, Python execution, and automatic exercise grading. MVP: Part I (Chapters 1–11). Solo developer, local-first.

## Working Style

- **Step-by-step**: Walk through each task incrementally
- **Decision-driven**: Present 2-4 options with pros/cons for choices
- **Explain as you go**: Brief "why" for each action
- **Test-Driven Development**: Write tests first (Red), implement (Green), refactor

## Build & Test Commands

### Python
```bash
# Install dependencies
pip install -r requirements.txt

# Run all tests
pytest

# Run tests with coverage
pytest --cov=src --cov-report=term-missing

# Lint (when configured)
# ruff check .
```

## Pre-Commit Verification (MANDATORY)

```bash
# 1. Tests must pass
pytest

# 2. Lint (when ruff is added)
# ruff check .

# 3. Docs updated for any behavior or scope change
```

## Documentation Strategy

Update docs **with every commit**:
| Change | Update |
|--------|--------|
| New lesson or module | `docs/prd.md`, `docs/user-guide.md` |
| Exercise or quiz added | `docs/user-guide.md`, `docs/developer-guide.md` |
| Project structure changed | `docs/code-architecture.md`, `docs/developer-guide.md` |
| Behavior/scope changed | `docs/prd.md`, `docs/technical-design.md` |

## Workflow

Task tracking lives in `docs/backlog/`:
| File | Purpose |
|------|---------|
| `docs/backlog/README.md` | Status dashboard |
| `docs/backlog/epics/F*.md` | One file per feature |
| `docs/backlog/done/` | Completed epics |

## Available Skills

Invoke with slash commands or natural language:

| Skill | Use When |
|-------|----------|
| `/onboard` | First-time project setup |
| `/product-writer` | Define PRD, product design, technical design |
| `/orchestrator` | Backlog status, what's next, pick/complete tasks |
| `/code-architect` | Document code architecture from the codebase |
| `/spec-agent` | Break features into backlog tasks |
| `/coding-standards` | Conventions and TDD workflow |
| `/feature-integration` | End-to-end feature pipeline |
| `/review` | Pre-commit/PR review |
| `/debugging` | Systematic bug diagnosis |
| `/audit` | Quality scoring |
| `/backlog-regen` | Regenerate stale backlog from code |
| `/devops` | CI/CD, Docker, deployment |
| `/red-team` | Security review |
| `/designer` | UI/UX audit and design system |