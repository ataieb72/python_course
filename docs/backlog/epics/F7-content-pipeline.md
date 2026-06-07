# F7: Content Pipeline — PDF Extraction

**Feature:** F2 Lesson Viewer (content source)  
**Priority:** Medium — can parallel with F4–F6 using seed data  
**Source:** Technical Design §5.1

---

### F7-T01: PDF extractor CLI script ✅
**Type:** backend | **Effort:** L(8) | **Depends on:** F1-T04 | **Priority:** medium

#### What to Build
`scripts/extract_pdf.py` that parses `pythoncrashcourse.pdf` and outputs structured JSON.

#### Technical Details
- Files: `scripts/extract_pdf.py`
- Use `pypdf` for text extraction
- Detect `Chapter N:`, `Exercise N-M:` headers
- Strip running headers and page numbers
- Output to `content/course.json`, `content/chapters/`, `content/exercises/`

#### Acceptance Criteria
- [ ] Extracts all 20 chapter titles into course.json
- [ ] Detects exercise IDs matching book format (e.g. 2-1)
- [ ] Stores `pdf_page` reference per section
- [ ] CLI: `python scripts/extract_pdf.py --chapters 1 2`

#### Testing Requirements (TDD — write these FIRST)
- `test_detect_exercise_headers`
- `test_detect_chapter_boundaries`
- `test_strip_page_artifacts`

#### Documentation Updates
- `docs/developer-guide.md` — extraction workflow

---

### F7-T02: Extract and clean Chapter 1–2 content ✅
**Type:** docs | **Effort:** L(8) | **Depends on:** F7-T01 | **Priority:** medium

#### What to Build
Run extractor for Ch 1–2, manually review and fix PDF extraction artifacts in JSON files.

#### Technical Details
- Files: `content/chapters/ch01.json`, `ch02.json`, all `content/exercises/1-*.json`, `2-*.json`
- Fix broken words, merge split paragraphs, verify exercise prompts read naturally

#### Acceptance Criteria
- [ ] Ch 1–2 chapter reader text is readable without PDF artifacts
- [ ] All 14 exercises (3 + 11) have accurate prompt_md
- [ ] Exercise prompts match book intent (manual spot-check 5 exercises)

#### Testing Requirements (TDD — write these FIRST)
- `test_ch01_all_exercises_have_prompt_md`
- `test_ch02_exercise_count_is_11`

#### Documentation Updates
- None

---

### F7-T03: Chapter reader page ✅
**Type:** frontend | **Effort:** M(5) | **Depends on:** F2-T04, F3-T05, F7-T02 | **Priority:** medium

#### What to Build
`/chapter/:id` page rendering chapter prose with inline exercise links.

#### Technical Details
- Files: `frontend/src/pages/ChapterPage.tsx`
- Max-width 720px reading column per product design
- Exercise chips link to `/exercise/:id`

#### Acceptance Criteria
- [ ] Chapter text renders from API
- [ ] Exercise links navigate to workspace
- [ ] Partial content banner if sections missing

#### Testing Requirements (TDD — write these FIRST)
- `ChapterPage_renders_sections`
- `ChapterPage_links_to_exercises`

#### Documentation Updates
- None