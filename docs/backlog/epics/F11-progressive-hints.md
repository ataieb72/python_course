# F11: Progressive Hints (Post-MVP)

**Feature:** 3-level hint system  
**Priority:** High  
**Source:** PRD §8 F9, Product Design §Screen 2

---

### F11-T01: Multi-level HintPanel UI ✅
**Type:** frontend | **Effort:** S(2) | **Depends on:** F8-T02 | **Priority:** high

#### Acceptance Criteria
- [x] Failed check unlocks hints
- [x] First click reveals level 1; "Reveal next hint" shows levels 2–3
- [x] Hint level resets on pass, reset, or exercise change

#### Testing Requirements
- `HintPanel_shows_progressive_hints`

---

### F11-T02: Three hints per exercise ✅
**Type:** content | **Effort:** M(5) | **Depends on:** F11-T01 | **Priority:** high

#### Acceptance Criteria
- [x] All 179 exercises have exactly 3 hints
- [x] `scripts/add_progressive_hints.py` generates chapter-appropriate levels

#### Testing Requirements
- `test_all_exercises_have_three_progressive_hints`

---

### F11-T03: User guide update ✅
**Type:** docs | **Effort:** S(1) | **Depends on:** F11-T02 | **Priority:** low

#### Acceptance Criteria
- [x] User guide documents 3-level hint flow