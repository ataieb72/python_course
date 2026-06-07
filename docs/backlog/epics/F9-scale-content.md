# F9: Scale Content — Chapters 3–11

**Feature:** Post-MVP content expansion within Part I  
**Priority:** Low — after MVP core loop proven  
**Source:** PRD §8, Technical Design MVP Phase 5

---

### F9-T01: Extract Chapters 3–5 from PDF ✅
**Type:** docs | **Effort:** L(8) | **Depends on:** F7-T02 | **Priority:** low

#### What to Build
Run PDF extractor for chapters 3–5 (Lists, if Statements, Dictionaries). Clean and verify exercise prompts.

#### Acceptance Criteria
- [x] ~30 exercises extracted with prompts
- [x] Chapter reader text readable for ch03–ch05

#### Testing Requirements (TDD — write these FIRST)
- `test_ch03_through_ch05_exercise_files_exist`

#### Documentation Updates
- None

---

### F9-T02: Grader modules for Chapters 3–5 ✅
**Type:** backend | **Effort:** L(8) | **Depends on:** F9-T01, F6-T01 | **Priority:** low

#### What to Build
Grader files for all exercises in chapters 3–5.

#### Acceptance Criteria
- [x] Every exercise in ch03–05 has a grader
- [x] Pytest per grader

#### Testing Requirements (TDD — write these FIRST)
- Grader test files for each exercise

#### Documentation Updates
- None

---

### F9-T03: Extract Chapters 6–8 from PDF ✅
**Type:** docs | **Effort:** L(8) | **Depends on:** F9-T01 | **Priority:** low

#### What to Build
Extract chapters 6–8 (while Loops, Functions).

#### Acceptance Criteria
- [x] Exercises with `input()` have `stdin_lines` configured
- [x] Chapter content cleaned

#### Testing Requirements (TDD — write these FIRST)
- `test_input_exercises_have_stdin_lines`

#### Documentation Updates
- None

---

### F9-T04: Grader modules for Chapters 6–8 ✅
**Type:** backend | **Effort:** L(8) | **Depends on:** F9-T03, F6-T01 | **Priority:** low

#### What to Build
Graders for chapters 6–8 including input() exercises with stdin simulation.

#### Acceptance Criteria
- [x] input() exercises grade correctly with stdin_lines

#### Testing Requirements (TDD — write these FIRST)
- Grader tests with stdin scenarios

#### Documentation Updates
- None

---

### F9-T05: Extract Chapters 9–11 from PDF ✅
**Type:** docs | **Effort:** L(8) | **Depends on:** F9-T03 | **Priority:** low

#### What to Build
Extract chapters 9–11 (Classes, Files, Testing).

#### Acceptance Criteria
- [x] Ch 11 testing exercises have unittest-style graders where applicable

#### Testing Requirements (TDD — write these FIRST)
- `test_ch11_exercises_exist`

#### Documentation Updates
- None

---

### F9-T06: Grader modules for Chapters 9–11 ✅
**Type:** backend | **Effort:** L(8) | **Depends on:** F9-T05, F6-T01 | **Priority:** low

#### What to Build
Graders for chapters 9–11.

#### Acceptance Criteria
- [x] All Part I exercises (ch 1–11) have graders
- [x] 80%+ pass rate on spot-check of 10 random exercises

#### Testing Requirements (TDD — write these FIRST)
- Full grader test suite for ch09–11

#### Documentation Updates
- `docs/prd.md` — update MVP completion status