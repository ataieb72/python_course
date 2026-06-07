# F10: Chapter Reader UX (Post-MVP)

**Feature:** Lesson navigation and read-first flow  
**Priority:** High — first post-MVP deliverable  
**Source:** Product Design §3 Flow E, §4 Screen 3; user feedback

---

### F10-T01: Sidebar chapter reader links
**Type:** frontend | **Effort:** S(2) | **Depends on:** F9-T06 | **Priority:** high

#### What to Build
Add "Read chapter" entry under each chapter in the sidebar. Highlight active chapter when on `/chapter/:id`.

#### Acceptance Criteria
- [x] Each Part I chapter shows a Read chapter link when expanded
- [x] Link navigates to chapter reader page
- [x] Active state when viewing that chapter

#### Testing Requirements (TDD — write these FIRST)
- `CourseTree_shows_read_chapter_link`
- `CourseTree_highlights_active_chapter`

---

### F10-T02: Read-first home and exercise links
**Type:** frontend | **Effort:** S(2) | **Depends on:** F10-T01 | **Priority:** high

#### What to Build
Home page offers Read Chapter 1 as primary path. Exercise workspace links back to chapter reader.

#### Acceptance Criteria
- [x] New users land on chapter reader from home CTA
- [x] Exercise instructions include link to parent chapter

#### Testing Requirements (TDD — write these FIRST)
- `HomePage_offers_read_chapter_cta`
- `InstructionPanel_links_to_chapter`

---

### F10-T03: Documentation update
**Type:** docs | **Effort:** S(1) | **Depends on:** F10-T02 | **Priority:** low

#### What to Build
Update user guide for read → exercise flow.

#### Acceptance Criteria
- [x] User guide describes sidebar Read chapter links

#### Documentation Updates
- `docs/user-guide.md`