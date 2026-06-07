# F12: Part II Content (Post-MVP)

**Feature:** Chapters 12–20 — Alien Invasion, Data Viz, Django  
**Priority:** High  
**Source:** PRD §8, Product Design Part II

---

### F12-T01: Extract Part II from PDF ✅
**Type:** docs | **Effort:** L(8) | **Depends on:** F7-T02 | **Priority:** high

#### Acceptance Criteria
- [x] 56 exercises extracted (ch 12–20)
- [x] Chapter reader JSON for ch12–ch20
- [x] Prompts trimmed of PDF bleed-through

#### Testing Requirements
- `test_part2_exercise_files_exist`

---

### F12-T02: Unlock Part II in course tree ✅
**Type:** frontend | **Effort:** S(2) | **Depends on:** F12-T01 | **Priority:** high

#### Acceptance Criteria
- [x] `coming_soon: false` on Part II
- [x] Sidebar shows Part II exercises
- [x] Home dashboard tracks Part II progress

---

### F12-T03: Grader modules for Part II ✅
**Type:** backend | **Effort:** L(8) | **Depends on:** F12-T01 | **Priority:** high

#### Acceptance Criteria
- [x] All 56 Part II exercises have graders
- [x] Pattern-based grading for Pygame, matplotlib, Django project exercises
- [x] Generator: `scripts/generate_ch1220_graders.py`

#### Testing Requirements
- `test_ch12_through_ch20_graders_exist_for_all_part_ii`

#### Notes
- Full Pygame/Django runtime grading deferred; graders check code structure and milestones.