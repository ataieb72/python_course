# F2: Backend Core — Content & Progress API

**Feature:** F1 Course Navigator, F2 Lesson Viewer, F5 Progress (API layer)  
**Priority:** High — unblocks frontend  
**Source:** Technical Design §2.3, §3.3

---

### F2-T01: SQLite models and database initialization ✅
**Type:** backend | **Effort:** M(5) | **Depends on:** F1-T01 | **Priority:** high

#### What to Build
SQLAlchemy models for `exercise_progress`, `run_history`, `app_state`. Auto-create tables on startup.

#### Technical Details
- Files: `backend/app/models/`, `backend/app/database.py`
- Schema per technical design §3.3
- WAL mode enabled; DB at `data/app.db`

#### Acceptance Criteria
- [ ] Tables created on first app start
- [ ] `data/` directory auto-created
- [ ] `data/app.db` in `.gitignore`

#### Testing Requirements (TDD — write these FIRST)
- `test_tables_created_on_init`
- `test_exercise_progress_crud`

#### Documentation Updates
- `docs/database-schema.md` — full SQLite schema

---

### F2-T02: Content loader service ✅
**Type:** backend | **Effort:** M(5) | **Depends on:** F1-T04 | **Priority:** high

#### What to Build
Service to load `course.json`, chapter JSON, and exercise JSON from `content/` directory with in-memory cache.

#### Technical Details
- Files: `backend/app/services/content_loader.py`, `backend/app/schemas/content.py`
- Pydantic models for Course, Chapter, Exercise
- Raise 404 for missing exercise/chapter IDs

#### Acceptance Criteria
- [ ] `load_course()` returns full tree
- [ ] `load_exercise("2-1")` returns exercise with prompt and starter code
- [ ] `load_chapter(2)` returns chapter sections

#### Testing Requirements (TDD — write these FIRST)
- `load_exercise_valid_id_returns_exercise`
- `load_exercise_invalid_id_raises_not_found`

#### Documentation Updates
- None

---

### F2-T03: GET /course endpoint with completion flags ✅
**Type:** backend | **Effort:** M(5) | **Depends on:** F2-T01, F2-T02 | **Priority:** high

#### What to Build
`GET /api/v1/course` merges content tree with SQLite completion status.

#### Technical Details
- Files: `backend/app/routers/content.py`
- Response schema per technical design §2.3
- Include `stats.total_exercises` and `stats.completed`

#### Acceptance Criteria
- [ ] Returns parts, chapters, exercises with `completed` boolean
- [ ] Returns per-chapter `completion_percent`
- [ ] Response time < 100ms for Ch 1–2 seed data

#### Testing Requirements (TDD — write these FIRST)
- `get_course_returns_200_with_parts`
- `get_course_marks_completed_exercises`

#### Documentation Updates
- `docs/api-reference.md` — confirm endpoint documented

---

### F2-T04: GET /exercises/{id} and /chapters/{id} endpoints ✅
**Type:** backend | **Effort:** M(5) | **Depends on:** F2-T02, F2-T01 | **Priority:** high

#### What to Build
Exercise detail endpoint merges JSON content with saved code from SQLite. Chapter endpoint returns prose sections.

#### Technical Details
- Files: `backend/app/routers/content.py`
- `GET /api/v1/exercises/{exercise_id}`
- `GET /api/v1/chapters/{chapter_id}`
- `GET /api/v1/exercises/{exercise_id}/navigation` (prev/next IDs)

#### Acceptance Criteria
- [ ] Exercise response includes `saved_code` (or starter if none saved)
- [ ] Updates `last_visited` timestamp on exercise GET
- [ ] Navigation returns adjacent exercise IDs within chapter

#### Testing Requirements (TDD — write these FIRST)
- `get_exercise_returns_saved_code`
- `get_exercise_updates_last_visited`
- `get_chapter_returns_sections`

#### Documentation Updates
- `docs/api-reference.md`

---

### F2-T05: Progress API endpoints ✅
**Type:** backend | **Effort:** M(5) | **Depends on:** F2-T01 | **Priority:** high

#### What to Build
`GET /progress`, `GET /progress/last`, `PUT /exercises/{id}/code`, `POST /exercises/{id}/complete`

#### Technical Details
- Files: `backend/app/routers/progress.py`
- PUT code: upsert `exercise_progress.saved_code`
- POST complete: set `completed=true`, `completed_at=now`
- GET last: read `app_state.last_exercise_id`

#### Acceptance Criteria
- [ ] Auto-save PUT persists code across requests
- [ ] GET /progress/last returns most recent exercise
- [ ] POST complete updates course tree completion flags

#### Testing Requirements (TDD — write these FIRST)
- `put_code_saves_and_retrieves`
- `post_complete_marks_exercise_done`
- `get_progress_last_returns_recent`

#### Documentation Updates
- `docs/api-reference.md`