# F6: Grading & Completion

**Feature:** F4 Check Answer, F5 Progress Tracking  
**Priority:** High  
**Source:** Technical Design §3.2, MVP Phase 3

---

### F6-T01: Grader service orchestration ✅
**Type:** backend | **Effort:** L(8) | **Depends on:** F5-T01 | **Priority:** high

#### What to Build
Service that runs user code via executor, then applies grader (output_equals, output_contains, output_regex, or module).

#### Technical Details
- Files: `backend/app/services/grader.py`
- Load grader module dynamically from `graders/` path in exercise JSON
- Unified `grade(exercise_id, code)` → pass/fail + feedback + hint

#### Acceptance Criteria
- [ ] Supports all four grader types from technical design §3.2
- [ ] Module grader exceptions return safe error message
- [ ] Returns expected vs actual on failure when applicable

#### Testing Requirements (TDD — write these FIRST)
- `grade_output_equals_passes`
- `grade_output_equals_fails_with_diff`
- `grade_module_grader_loads_and_runs`
- `grade_module_exception_returns_safe_error`

#### Documentation Updates
- None

---

### F6-T02: Grader modules for Chapter 1 exercises ✅
**Type:** backend | **Effort:** M(5) | **Depends on:** F6-T01, F1-T04 | **Priority:** high

#### What to Build
Grader Python files for exercises 1-1, 1-2, 1-3 with appropriate validation logic.

#### Technical Details
- Files: `backend/graders/ch01/ex_1_1.py`, `ex_1_2.py`, `ex_1_3.py`
- 1-1: research exercise — may use `output_contains` or manual pass with any output
- 1-2: Hello World — `output_equals` "Hello Python world!" or similar
- 1-3: open-ended — `module` grader checking print output

#### Acceptance Criteria
- [ ] Each grader has corresponding pytest in `backend/tests/graders/`
- [ ] Correct solutions pass; common mistakes fail with helpful feedback

#### Testing Requirements (TDD — write these FIRST)
- `test_ex_1_1_grader_correct_solution`
- `test_ex_1_2_grader_typo_fails`
- `test_ex_1_3_grader_passes_valid_output`

#### Documentation Updates
- None

---

### F6-T03: Grader modules for Chapter 2 exercises ✅
**Type:** backend | **Effort:** L(8) | **Depends on:** F6-T01, F1-T04 | **Priority:** high

#### What to Build
Graders for exercises 2-1 through 2-11 covering variables, strings, numbers, comments.

#### Technical Details
- Files: `backend/graders/ch02/ex_2_1.py` … `ex_2_11.py`
- Mix of `output_contains`, `output_regex`, and `module` graders
- Hints defined in grader return or exercise JSON

#### Acceptance Criteria
- [ ] All 11 Ch 2 exercises have working graders
- [ ] Each grader tested with at least 2 cases (pass + fail)

#### Testing Requirements (TDD — write these FIRST)
- One pytest file per grader: `test_ex_2_N_grader.py`

#### Documentation Updates
- None

---

### F6-T04: POST /execute/check endpoint ✅
**Type:** backend | **Effort:** M(5) | **Depends on:** F6-T01 | **Priority:** high

#### What to Build
`POST /api/v1/execute/check` — run grader, on pass mark exercise complete, increment attempt_count.

#### Technical Details
- Files: `backend/app/routers/execute.py`
- On pass: call progress service to set `completed=true`
- Response schema per technical design §2.3

#### Acceptance Criteria
- [ ] Pass response includes `passed: true` and feedback
- [ ] Fail response includes expected/actual when available
- [ ] Completion persists in SQLite

#### Testing Requirements (TDD — write these FIRST)
- `post_check_pass_marks_complete`
- `post_check_fail_does_not_mark_complete`
- `post_check_increments_attempt_count`

#### Documentation Updates
- `docs/api-reference.md`

---

### F6-T05: Result banner and Check button wiring ✅
**Type:** frontend | **Effort:** M(5) | **Depends on:** F6-T04, F4-T04, F5-T05 | **Priority:** high

#### What to Build
Check Answer button calls POST /execute/check. ResultBanner shows pass (green) or fail (red) with feedback.

#### Technical Details
- Files: `frontend/src/components/Exercise/ResultBanner.tsx`, `frontend/src/hooks/useCheck.ts`
- Ctrl+Shift+Enter triggers Check
- On pass: subtle success animation; refresh course tree checkmarks

#### Acceptance Criteria
- [ ] Pass shows green banner "Correct! Great work."
- [ ] Fail shows expected vs actual when provided
- [ ] Sidebar checkmark updates without full page reload

#### Testing Requirements (TDD — write these FIRST)
- `ResultBanner_shows_success_on_pass`
- `ResultBanner_shows_feedback_on_fail`

#### Documentation Updates
- None

---

### F6-T06: Sidebar completion state refresh ✅
**Type:** frontend | **Effort:** S(2) | **Depends on:** F6-T05, F3-T04 | **Priority:** medium

#### What to Build
Invalidate TanStack Query course cache after successful check so sidebar shows ✅ immediately.

#### Technical Details
- Files: update `useCheck.ts`, `useCourse` query keys
- `queryClient.invalidateQueries(['course'])`

#### Acceptance Criteria
- [ ] Checkmark appears in sidebar within 1s of passing
- [ ] Home progress ring updates on return

#### Testing Requirements (TDD — write these FIRST)
- `useCheck_invalidates_course_query_on_pass`

#### Documentation Updates
- None