# F3: Frontend Shell — Navigation & Layout

**Feature:** F1 Course Navigator, Home resume  
**Priority:** High  
**Source:** Product Design §4 Screens 1 & 5, §6 Design Tokens

---

### F3-T01: React Router and page routes ✅
**Type:** frontend | **Effort:** S(2) | **Depends on:** F1-T02 | **Priority:** high

#### What to Build
Routes: `/`, `/course`, `/chapter/:id`, `/exercise/:id`, `/progress`

#### Technical Details
- Files: `frontend/src/router.tsx`, `frontend/src/pages/`
- TanStack Query provider at app root
- 404 fallback page

#### Acceptance Criteria
- [ ] All five routes render placeholder pages
- [ ] URL `/exercise/2-1` loads Exercise page

#### Testing Requirements (TDD — write these FIRST)
- `router_navigates_to_exercise_page`

#### Documentation Updates
- None

---

### F3-T02: Typed API client ✅
**Type:** frontend | **Effort:** M(5) | **Depends on:** F1-T02 | **Priority:** high

#### What to Build
Fetch wrapper with TypeScript types matching backend response schemas.

#### Technical Details
- Files: `frontend/src/api/client.ts`, `frontend/src/api/types.ts`
- Functions: `getCourse()`, `getExercise(id)`, `getChapter(id)`, `getProgress()`, `getLastExercise()`
- Base URL: `/api/v1`

#### Acceptance Criteria
- [ ] All content/progress GET functions typed
- [ ] API errors throw typed `ApiError` with status and detail

#### Testing Requirements (TDD — write these FIRST)
- `apiClient_parses_course_response`
- `apiClient_throws_on_404`

#### Documentation Updates
- None

---

### F3-T03: Design tokens and global styles ✅
**Type:** frontend | **Effort:** S(2) | **Depends on:** F1-T02 | **Priority:** medium

#### What to Build
CSS variables for colors, typography, spacing per product design §6.

#### Technical Details
- Files: `frontend/src/styles/tokens.css`, `frontend/src/styles/global.css`
- Python blue primary, yellow accent, editor dark theme vars

#### Acceptance Criteria
- [ ] All design tokens from product design §6 defined as CSS variables
- [ ] Base font: Inter; mono: JetBrains Mono

#### Testing Requirements (TDD — write these FIRST)
- Visual review — tokens applied to layout shell

#### Documentation Updates
- None

---

### F3-T04: Sidebar course tree component ✅
**Type:** frontend | **Effort:** L(8) | **Depends on:** F2-T03, F3-T02 | **Priority:** high

#### What to Build
Collapsible sidebar showing Part I › Chapters › Exercises with completion checkmarks.

#### Technical Details
- Files: `frontend/src/components/Sidebar/Sidebar.tsx`, `CourseTree.tsx`
- Fetch course via `useCourse()` hook
- Highlight current exercise; ✅ on completed
- Part II grayed with "Coming soon"

#### Acceptance Criteria
- [ ] Tree matches product design Screen 5 states
- [ ] Click exercise navigates to `/exercise/:id`
- [ ] Collapse toggle works (240px ↔ 56px)

#### Testing Requirements (TDD — write these FIRST)
- `CourseTree_renders_chapters`
- `CourseTree_shows_checkmark_for_completed`

#### Documentation Updates
- None

---

### F3-T05: App layout shell with sidebar ✅
**Type:** frontend | **Effort:** M(5) | **Depends on:** F3-T03, F3-T04 | **Priority:** high

#### What to Build
Persistent layout: sidebar left, main content right, responsive drawer on tablet.

#### Technical Details
- Files: `frontend/src/components/Layout/AppLayout.tsx`
- Breakpoints per product design §7

#### Acceptance Criteria
- [ ] Sidebar persists across all pages except Home (optional full-width Home)
- [ ] Mobile: sidebar becomes overlay drawer

#### Testing Requirements (TDD — write these FIRST)
- `AppLayout_renders_sidebar_and_main`

#### Documentation Updates
- None

---

### F3-T06: Home page with resume CTA ✅
**Type:** frontend | **Effort:** M(5) | **Depends on:** F2-T05, F3-T02, F3-T05 | **Priority:** high

#### What to Build
Dashboard with progress ring, "Continue where you left off" card, Part I/II progress bars.

#### Technical Details
- Files: `frontend/src/pages/HomePage.tsx`, `frontend/src/components/ProgressRing.tsx`
- Fetch `GET /progress` and `GET /progress/last`
- Empty state: "Start Chapter 1" → `/exercise/1-1`

#### Acceptance Criteria
- [ ] Resume button navigates to last exercise
- [ ] Progress ring shows overall completion %
- [ ] First-time user sees "Start Chapter 1"

#### Testing Requirements (TDD — write these FIRST)
- `HomePage_shows_resume_when_last_exercise_exists`
- `HomePage_shows_start_cta_when_no_progress`

#### Documentation Updates
- None