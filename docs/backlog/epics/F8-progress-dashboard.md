# F8: Progress Dashboard & Polish

**Feature:** F5 Progress Tracking, MVP polish  
**Priority:** Medium — after core loop works  
**Source:** Product Design §4 Screen 4, MVP Phase 4

---

### F8-T01: Progress dashboard page ✅
**Type:** frontend | **Effort:** M(5) | **Depends on:** F2-T05, F3-T05 | **Priority:** medium

#### What to Build
`/progress` page with per-chapter cards, completion bars, exercise checklists.

#### Technical Details
- Files: `frontend/src/pages/ProgressPage.tsx`, `frontend/src/components/ChapterCard.tsx`
- Fetch `GET /progress` + course tree
- "Next up" suggestion links to first incomplete exercise

#### Acceptance Criteria
- [x] Summary row: total, completed, remaining
- [x] Each chapter card shows progress bar and %
- [x] Click incomplete exercise opens workspace

#### Testing Requirements (TDD — write these FIRST)
- `ProgressPage_shows_chapter_completion`
- `ProgressPage_suggests_next_exercise`

#### Documentation Updates
- `docs/user-guide.md` — how to track progress

---

### F8-T02: Hint button (level 1) ✅
**Type:** frontend | **Effort:** S(2) | **Depends on:** F6-T05, F1-T04 | **Priority:** low

#### What to Build
Hint button reveals first hint from exercise JSON `hints[0]` after a failed check.

#### Technical Details
- Files: `frontend/src/components/Exercise/HintPanel.tsx`
- Disabled until first failed check attempt
- Progressive hints (levels 2–3) deferred post-MVP

#### Acceptance Criteria
- [x] Hint disabled before first check attempt
- [x] After fail, Hint reveals first hint text
- [x] Hint panel collapsible

#### Testing Requirements (TDD — write these FIRST)
- `HintPanel_hidden_until_failed_check`

#### Documentation Updates
- None

---

### F8-T03: End-to-end smoke test script ✅
**Type:** test | **Effort:** M(5) | **Depends on:** F6-T05, F8-T01 | **Priority:** medium

#### What to Build
Script or Playwright test: open app → navigate to 2-1 → write code → Run → Check → verify pass.

#### Technical Details
- Files: `backend/tests/e2e/test_happy_path.py` or `frontend/e2e/exercise.spec.ts`
- Run in CI later (F9)

#### Acceptance Criteria
- [x] Full Run → Check → complete flow passes against live local servers
- [x] Documented in developer-guide as manual E2E checklist minimum

#### Testing Requirements (TDD — write these FIRST)
- E2E test itself is the deliverable

#### Documentation Updates
- `docs/developer-guide.md`

---

### F8-T04: Update developer and user guides ✅
**Type:** docs | **Effort:** S(2) | **Depends on:** F6-T05 | **Priority:** low

#### What to Build
Finalize `docs/developer-guide.md` and `docs/user-guide.md` for MVP launch.

#### Technical Details
- Setup, start, test, add exercise/grader workflow
- User: how to navigate, run, check, track progress

#### Acceptance Criteria
- [x] New developer can set up and run app from docs alone
- [x] User guide covers complete exercise flow

#### Testing Requirements (TDD — write these FIRST)
- Manual: follow developer guide from scratch on clean machine

#### Documentation Updates
- `docs/developer-guide.md`, `docs/user-guide.md`