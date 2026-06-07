# Python Crash Course Web App — Product Requirements Document

## 1. Document Info

| Field | Value |
|-------|-------|
| Version | 0.3 |
| Status | Part I MVP complete |
| Authors | Ahmed |
| Last Updated | 2026-06-07 |
| Source Material | *Python Crash Course* by Eric Matthes (owned copy) |

### Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | 2026-06-07 | — | Initial scaffold |
| 0.2 | 2026-06-07 | Ahmed | Defined web app vision from owned PDF |
| 0.3 | 2026-06-07 | Ahmed | Part I complete: 123 exercises, all graders (Ch 1–11) |

## 2. Background & Context

The user owns *Python Crash Course* (562-page PDF, `pythoncrashcourse.pdf`). The book is a hands-on, project-based introduction covering:

- **Part I — Basics:** Chapters 1–11 (variables, lists, dicts, functions, classes, files, testing)
- **Part II — Projects:** Alien Invasion (Pygame), Data Visualization (matplotlib), Web Apps (Django)

Reading a PDF and switching to a separate editor is friction-heavy. Learners lose context, have no instant feedback, and must manually verify whether their code is correct.

## 3. Problem Statement

| Pain Point | Evidence | Consequence |
|------------|----------|-------------|
| Context switching | PDF on one screen, IDE/terminal on another | Slower progress, broken focus |
| No instant validation | User runs code and guesses if output is right | Bad habits, uncertainty |
| No progress tracking | No record of which exercises are done | Hard to resume, easy to skip |
| Setup friction | Book assumes local Python install | Extra steps before learning |

**Goal:** Replace the PDF+editor workflow with a single interactive web app where the user reads, codes, runs, and gets corrected — all in one place.

## 4. Target Personas

**Ahmed (primary)** — Course owner and sole user initially.
- Owns the book, wants to work through it systematically
- Wants to write real Python scripts, not just read
- Expects exercises to be checked automatically
- Uses Windows, Python 3.13 installed locally

**Future learner (secondary)** — If the app is shared later.
- Beginner programmer following a structured path
- Needs clear instructions, hints, and forgiving error messages

## 5. Product Vision

**North star:** An interactive companion app for *Python Crash Course* — every chapter, every exercise, with a built-in editor and automatic grading.

**6-month success:** All Part I chapters (1–11) and exercises are available in the app with working code execution and grading. Progress is saved locally. **Status (2026-06-07): achieved** — 123 exercises with automated graders across Chapters 1–11.

**1-year stretch (2026-06-07):** Part II (ch 12–20) added — **179 total exercises**, progressive 3-level hints, chapter readers for all 20 chapters.

**1-year success:** All three Part II projects are supported (including multi-file projects where feasible). App is polished, fast, and deployable.

## 6. Goals & Success Metrics

| Goal | Metric |
|------|--------|
| Complete exercises in-app | 80%+ of Part I exercises have automated graders (**100% — 123/123**) |
| Reduce friction | Open app → resume last exercise in < 5 seconds |
| Accurate grading | < 5% false positives/negatives on exercise checks |
| Faithful to book | Chapter order and exercise IDs match the book (e.g. Exercise 2-1) |

## 7. Features — MVP Scope

### F1: Course Navigator

Browse the full book structure: parts → chapters → sections → exercises.

**User stories:**
- **US-01:** As a learner, I can see all 20 chapters in order so I know where I am in the course.
- **US-02:** As a learner, I can click an exercise (e.g. 2-1) and jump directly to it.
- **US-03:** As a learner, I can see which exercises I've completed.

**Acceptance criteria:**
- Sidebar shows Part I / Part II hierarchy
- Each exercise links to a dedicated page
- Completed exercises show a checkmark

### F2: Lesson & Exercise Viewer

Display chapter content and exercise instructions from the book.

**User stories:**
- **US-04:** As a learner, I can read the exercise prompt without opening the PDF.
- **US-05:** As a learner, I can see the related chapter context above the exercise.

**Acceptance criteria:**
- Exercise page shows: chapter title, exercise ID, full prompt text
- Book content extracted from owned PDF (not third-party source)

### F3: In-Browser Code Editor

Write and edit Python scripts inside the app.

**User stories:**
- **US-06:** As a learner, I can type Python code in a syntax-highlighted editor.
- **US-07:** As a learner, my code is preserved when I navigate away and come back.

**Acceptance criteria:**
- Editor supports Python syntax highlighting
- Code auto-saves per exercise
- Default starter code provided where the book suggests it

### F4: Run & Check Code

Execute Python and validate against exercise expectations.

**User stories:**
- **US-08:** As a learner, I can click "Run" and see stdout/stderr output.
- **US-09:** As a learner, I can click "Check" and get pass/fail with feedback.
- **US-10:** As a learner, I see a helpful hint when my answer is wrong (not just "incorrect").

**Acceptance criteria:**
- Run executes user code safely (sandboxed)
- Check runs hidden test cases per exercise
- Feedback shows expected vs actual output when applicable
- Timeout on long-running or infinite loops

### F5: Progress Tracking

Track completion across the course.

**User stories:**
- **US-11:** As a learner, completed exercises stay marked when I reopen the app.
- **US-12:** As a learner, I can see overall progress (e.g. 12/45 exercises done).

**Acceptance criteria:**
- Progress stored locally (SQLite or browser storage for MVP)
- Dashboard shows per-chapter completion percentage

## 8. Features — Post-MVP Backlog

| Feature | Notes |
|---------|-------|
| F6: Part II — Alien Invasion | Multi-file Pygame project; harder to sandbox |
| F7: Part II — Data Visualization | matplotlib output rendering in browser |
| F8: Part II — Django | Full web project; may link out to local dev |
| F9: Hints system | Progressive hints per exercise ✅ (3 levels) |
| F12: Part II content | Ch 12–20 extracted with graders ✅ |
| F10: Dark mode | Editor and UI theme |
| F11: Deploy online | Access from any device |
| F12: PDF sync | Side-by-side PDF viewer |

## 9. Constraints & Dependencies

- Source: owned PDF (`pythoncrashcourse.pdf`) — personal use
- Python 3.13+ (modern syntax; book covers Python 2 and 3 but we target 3.x)
- Windows primary; should work cross-platform
- MVP runs locally first
- Some exercises require `input()` — runner must simulate stdin
- Pygame/Django projects need special handling (post-MVP)

## 10. Risks & Open Questions

| Risk / Question | Status |
|-----------------|--------|
| PDF text extraction quality | To test — may need manual cleanup per chapter |
| Sandboxing user Python code | Use subprocess with timeout + restricted imports for MVP |
| Exercises with open-ended answers | Grade on output patterns, not exact code structure |
| Multi-file projects (Part II) | Defer — may need different UX |
| Local only vs deployed? | **Default: local first** — confirm with user |

## 11. Glossary

| Term | Definition |
|------|------------|
| Exercise | A numbered task from the book (e.g. Exercise 2-1) |
| Chapter | One of 20 book chapters |
| Grader | Hidden test logic that validates user code |
| Run | Execute code and show output (no pass/fail) |
| Check | Execute code and compare against expected result |