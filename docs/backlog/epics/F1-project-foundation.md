# F1: Project Foundation

**Feature:** Monorepo skeleton, dev tooling, seed content  
**Priority:** Blocking — all other epics depend on this  
**Source:** Technical Design §1.3, §1.5, MVP Phase 1

---

### F1-T01: Scaffold FastAPI backend structure ✅
**Type:** backend | **Effort:** S(2) | **Depends on:** — | **Priority:** high

#### What to Build
Create `backend/` with FastAPI app entry point, config, CORS for `localhost:5173`, health check, and pytest setup.

#### Technical Details
- Files: `backend/app/main.py`, `backend/app/config.py`, `backend/requirements.txt`
- Endpoints: `GET /health`, `GET /api/v1/health`
- Patterns: Pydantic Settings, router prefix `/api/v1`

#### Acceptance Criteria
- [ ] `uvicorn app.main:app --reload` starts on port 8000
- [ ] `GET /health` returns `{"status": "ok"}`
- [ ] CORS allows frontend origin

#### Testing Requirements (TDD — write these FIRST)
- `test_health_returns_ok` — httpx AsyncClient GET /health → 200

#### Documentation Updates
- `docs/developer-guide.md` — backend setup commands

---

### F1-T02: Scaffold React + Vite frontend ✅
**Type:** frontend | **Effort:** S(2) | **Depends on:** — | **Priority:** high

#### What to Build
Create `frontend/` with Vite + React + TypeScript, dev proxy to backend `:8000`, base layout component.

#### Technical Details
- Files: `frontend/package.json`, `frontend/vite.config.ts`, `frontend/src/App.tsx`
- Proxy: `/api` → `http://localhost:8000`
- Dependencies: react-router-dom, @tanstack/react-query

#### Acceptance Criteria
- [ ] `npm run dev` starts on port 5173
- [ ] App renders placeholder "Python Crash Course"
- [ ] API proxy configured in vite.config.ts

#### Testing Requirements (TDD — write these FIRST)
- `App_renders_title` — Vitest smoke test

#### Documentation Updates
- `docs/developer-guide.md` — frontend setup commands

---

### F1-T03: Create unified dev start script ✅
**Type:** infra | **Effort:** S(2) | **Depends on:** F1-T01, F1-T02 | **Priority:** medium

#### What to Build
PowerShell script `scripts/start.ps1` that launches backend and frontend in parallel.

#### Technical Details
- Files: `scripts/start.ps1`
- Start uvicorn and npm run dev in separate processes
- Print URLs on success

#### Acceptance Criteria
- [ ] Single command starts both servers
- [ ] Ctrl+C stops both processes on Windows

#### Testing Requirements (TDD — write these FIRST)
- Manual smoke test — script starts both, browser loads frontend

#### Documentation Updates
- `docs/developer-guide.md`, `.grok/project-instructions.md`

---

### F1-T04: Seed course.json for Chapters 1–2 ✅
**Type:** docs | **Effort:** M(5) | **Depends on:** F1-T01 | **Priority:** high

#### What to Build
Create `content/course.json` and sample exercise JSON for Ch 1–2 with correct book structure (3 + 11 exercises).

#### Technical Details
- Files: `content/course.json`, `content/exercises/1-1.json` … `2-11.json`
- Match book exercise IDs and titles from PDF TOC
- Include `starter_code`, `prompt_md` placeholders, `grader.path` refs

#### Acceptance Criteria
- [ ] `course.json` has Part I with chapters 1–2 and all exercise refs
- [ ] Each exercise JSON validates against schema in technical design §3.1
- [ ] Part II listed as `coming_soon: true`

#### Testing Requirements (TDD — write these FIRST)
- `test_course_json_loads` — valid JSON, expected chapter count
- `test_all_exercise_files_exist` — every ref in course.json has a file

#### Documentation Updates
- `docs/database-schema.md` — reference content JSON schema