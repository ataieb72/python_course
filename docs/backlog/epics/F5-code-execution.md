# F5: Code Execution

**Feature:** F4 Run Code  
**Priority:** High  
**Source:** Technical Design §2.3, §6.2, MVP Phase 2

---

### F5-T01: Python executor service with subprocess sandbox ✅
**Type:** backend | **Effort:** L(8) | **Depends on:** F1-T01 | **Priority:** high

#### What to Build
Service that writes user code to a temp file, runs `python` via subprocess with 5s timeout, captures stdout/stderr/exit code.

#### Technical Details
- Files: `backend/app/services/executor.py`
- Pre-check syntax via `compile()` before subprocess
- `tempfile.TemporaryDirectory` for isolation
- Config: `execution_timeout_sec`, `python_executable`

#### Acceptance Criteria
- [ ] Simple `print("hello")` returns stdout in < 1s
- [ ] Infinite loop killed after 5s with `timed_out: true`
- [ ] Syntax error returned without running subprocess
- [ ] Temp directory deleted after each run

#### Testing Requirements (TDD — write these FIRST)
- `execute_print_hello_returns_stdout`
- `execute_syntax_error_returns_stderr`
- `execute_infinite_loop_times_out`
- `execute_cleanup_removes_temp_files`

#### Documentation Updates
- None

---

### F5-T02: Stdin injection for input() exercises ✅
**Type:** backend | **Effort:** M(5) | **Depends on:** F5-T01 | **Priority:** medium

#### What to Build
Support `stdin_lines` from exercise JSON — pipe lines to subprocess stdin.

#### Technical Details
- Files: `backend/app/services/executor.py`
- Read `stdin_lines` from exercise config when `requires_input: true`
- Join lines with newlines for stdin pipe

#### Acceptance Criteria
- [ ] Code using `input()` twice works with two stdin lines
- [ ] Missing stdin for input exercise returns helpful error

#### Testing Requirements (TDD — write these FIRST)
- `execute_with_stdin_reads_input_lines`

#### Documentation Updates
- None

---

### F5-T03: POST /execute/run endpoint ✅
**Type:** backend | **Effort:** M(5) | **Depends on:** F5-T01 | **Priority:** high

#### What to Build
`POST /api/v1/execute/run` accepting code + exercise_id, returning execution result.

#### Technical Details
- Files: `backend/app/routers/execute.py`, `backend/app/schemas/execute.py`
- Request/response per technical design §2.3
- RFC 7807 errors for timeout (408)

#### Acceptance Criteria
- [ ] Returns stdout, stderr, exit_code, duration_ms, timed_out
- [ ] Logs execution to `run_history` table
- [ ] Never hangs — always returns within 6s

#### Testing Requirements (TDD — write these FIRST)
- `post_run_returns_stdout`
- `post_run_timeout_returns_408`

#### Documentation Updates
- `docs/api-reference.md`

---

### F5-T04: Output panel component ✅
**Type:** frontend | **Effort:** M(5) | **Depends on:** F4-T01 | **Priority:** high

#### What to Build
Monospace output area below editor showing stdout (default), stderr (red), duration.

#### Technical Details
- Files: `frontend/src/components/Exercise/OutputPanel.tsx`
- `aria-live="polite"` for screen readers
- Empty state: "Click Run to see output"

#### Acceptance Criteria
- [ ] stdout rendered in monospace
- [ ] stderr shown in error color
- [ ] Traceback formatted readably

#### Testing Requirements (TDD — write these FIRST)
- `OutputPanel_renders_stdout`
- `OutputPanel_renders_stderr_in_red`

#### Documentation Updates
- None

---

### F5-T05: Wire Run button to execution API ✅
**Type:** frontend | **Effort:** M(5) | **Depends on:** F5-T03, F5-T04, F4-T04 | **Priority:** high

#### What to Build
Run button calls POST /execute/run, shows spinner, makes editor read-only during run, displays result.

#### Technical Details
- Files: `frontend/src/hooks/useExecute.ts`, update `ExercisePage.tsx`
- Ctrl+Enter triggers Run
- Re-enable editor after response

#### Acceptance Criteria
- [ ] Run shows spinner within 300ms of click
- [ ] Output panel updates with result
- [ ] Error tracebacks highlight error line in editor (stretch — optional)

#### Testing Requirements (TDD — write these FIRST)
- `useExecute_calls_run_endpoint`
- `useExecute_sets_loading_state`

#### Documentation Updates
- None