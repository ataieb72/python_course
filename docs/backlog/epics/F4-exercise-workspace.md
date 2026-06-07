# F4: Exercise Workspace

**Feature:** F2 Lesson Viewer, F3 Code Editor  
**Priority:** High — core user experience  
**Source:** Product Design §4 Screen 2

---

### F4-T01: Exercise page with breadcrumb and layout ✅
**Type:** frontend | **Effort:** M(5) | **Depends on:** F3-T01, F2-T04 | **Priority:** high

#### What to Build
Three-zone exercise workspace: instructions left, editor right, output bottom.

#### Technical Details
- Files: `frontend/src/pages/ExercisePage.tsx`, `frontend/src/components/Breadcrumb.tsx`
- `useExercise(id)` hook via TanStack Query
- Breadcrumb: Part I › Ch 2 › Exercise 2-1

#### Acceptance Criteria
- [ ] Layout matches product design diagram (40/60 split desktop)
- [ ] Loading skeleton while exercise fetches
- [ ] 404 state for invalid exercise ID

#### Testing Requirements (TDD — write these FIRST)
- `ExercisePage_renders_exercise_title`
- `ExercisePage_shows_loading_skeleton`

#### Documentation Updates
- None

---

### F4-T02: Monaco code editor integration ✅
**Type:** frontend | **Effort:** M(5) | **Depends on:** F4-T01 | **Priority:** high

#### What to Build
Monaco editor with Python syntax highlighting, dark theme, line numbers.

#### Technical Details
- Files: `frontend/src/components/Editor/CodeEditor.tsx`
- Package: `@monaco-editor/react`
- Theme: custom dark using `--color-editor-bg` tokens
- Props: `value`, `onChange`, `readOnly`

#### Acceptance Criteria
- [ ] Python syntax highlighting works
- [ ] Editor loads saved code from exercise API
- [ ] Ctrl+Enter keybinding reserved for Run (wired in F5)

#### Testing Requirements (TDD — write these FIRST)
- `CodeEditor_calls_onChange_when_text_changes`

#### Documentation Updates
- None

---

### F4-T03: Instruction panel with markdown rendering ✅
**Type:** frontend | **Effort:** S(2) | **Depends on:** F4-T01 | **Priority:** high

#### What to Build
Render `prompt_md` from exercise JSON as formatted HTML.

#### Technical Details
- Files: `frontend/src/components/Exercise/InstructionPanel.tsx`
- Package: `react-markdown` or similar
- Show exercise ID and title as heading

#### Acceptance Criteria
- [ ] Markdown renders headings, lists, code blocks
- [ ] Code blocks in instructions are copyable (not editable)

#### Testing Requirements (TDD — write these FIRST)
- `InstructionPanel_renders_markdown_headings`

#### Documentation Updates
- None

---

### F4-T04: Exercise toolbar component ✅
**Type:** frontend | **Effort:** S(2) | **Depends on:** F4-T01 | **Priority:** high

#### What to Build
Toolbar with Run, Check Answer, Reset, Hint buttons per product design button hierarchy.

#### Technical Details
- Files: `frontend/src/components/Exercise/Toolbar.tsx`
- Check disabled until F6 grading ready
- Reset shows confirm dialog

#### Acceptance Criteria
- [ ] Button order: Check (primary), Run (secondary), Hint, Reset
- [ ] Buttons show disabled/spinner states via props
- [ ] Reset confirm dialog prevents accidental code loss

#### Testing Requirements (TDD — write these FIRST)
- `Toolbar_disables_buttons_when_loading`

#### Documentation Updates
- None

---

### F4-T05: Auto-save code with debounce ✅
**Type:** frontend | **Effort:** M(5) | **Depends on:** F2-T05, F4-T02 | **Priority:** high

#### What to Build
Debounced PUT to save editor content 500ms after last keystroke. Toast on failure.

#### Technical Details
- Files: `frontend/src/hooks/useAutoSave.ts`
- API: `PUT /api/v1/exercises/{id}/code`
- Show subtle "Saved" indicator in editor header

#### Acceptance Criteria
- [ ] Code persists after navigating away and back
- [ ] Debounce is 500ms per technical design §6.1
- [ ] Failed save retries 3x then shows error toast

#### Testing Requirements (TDD — write these FIRST)
- `useAutoSave_debounces_put_requests`
- `useAutoSave_retries_on_failure`

#### Documentation Updates
- None

---

### F4-T06: Exercise prev/next navigation ✅
**Type:** frontend | **Effort:** S(2) | **Depends on:** F2-T04, F4-T01 | **Priority:** medium

#### What to Build
Arrow buttons in toolbar to navigate to previous/next exercise in chapter.

#### Technical Details
- Files: update `Toolbar.tsx`, use navigation endpoint
- Disable arrows at chapter boundaries

#### Acceptance Criteria
- [ ] ← → navigates between exercises in same chapter
- [ ] Auto-save triggers before navigation

#### Testing Requirements (TDD — write these FIRST)
- `ExerciseNav_disables_prev_on_first_exercise`

#### Documentation Updates
- None