# Python Crash Course Web App — Product Design Document

## 1. Design Principles

### 1.1 Book-first, not app-first
The UI follows the book's structure (parts → chapters → exercises). Navigation labels match the book exactly — "Chapter 2", "Exercise 2-1" — so the learner never has to mentally map app concepts to book concepts.

### 1.2 Code is the hero
The code editor and output panel get the most screen space. Reading material supports coding; it never pushes the editor below the fold on desktop.

### 1.3 Immediate feedback
Every action has a visible response within 300ms: button press states, auto-save indicator, run spinner, check result banner. Silence after clicking "Run" or "Check" is unacceptable.

### 1.4 Forgiving errors
Wrong answers show *what went wrong* and a nudge toward the fix — never a bare "Incorrect." Python tracebacks are formatted and truncated for beginners.

### 1.5 Resume instantly
Opening the app always offers a one-click path back to the last exercise. Progress is never lost; the learner should feel the app remembers them.

---

## 2. Information Architecture

```
App
├── Home (Dashboard)
│   ├── Resume last exercise
│   ├── Overall progress ring
│   └── Quick links: Part I, Part II
│
├── Course (Sidebar — always available)
│   ├── Part I: Basics
│   │   ├── Chapter 1: Getting Started
│   │   │   ├── [Reading] Setting Up Your Environment
│   │   │   ├── Exercise 1-1: python.org
│   │   │   ├── Exercise 1-2: Hello World Typos
│   │   │   └── Exercise 1-3: Infinite Skills
│   │   ├── Chapter 2: Variables and Simple Data Types
│   │   │   ├── Exercise 2-1 … 2-11
│   │   └── … Chapters 3–11
│   └── Part II: Projects
│       ├── Project 1: Alien Invasion (Ch 12–14)
│       ├── Project 2: Data Visualization (Ch 15–17)
│       └── Project 3: Web Applications (Ch 18–20)
│
├── Exercise Workspace (primary work surface)
│   ├── Breadcrumb: Part I › Ch 2 › Exercise 2-1
│   ├── Instruction panel
│   ├── Code editor
│   └── Output / feedback panel
│
├── Chapter Reader (optional read-only view)
│   └── Full chapter text, links to exercises inline
│
└── Progress
    ├── Per-chapter completion bars
    └── Exercise checklist
```

### Navigation model

| Level | Label format | Example |
|-------|--------------|---------|
| Part | `Part I: Basics` | Fixed book labels |
| Chapter | `Ch {n}: {title}` | `Ch 2: Variables and Simple Data Types` |
| Exercise | `Exercise {ch}-{n}: {title}` | `Exercise 2-1: Message` |
| Reading | Section title from book | `Hello World!` |

### URL structure

```
/                           → Home
/course                     → Course overview
/chapter/2                   → Chapter 2 reader
/exercise/2-1               → Exercise workspace
/progress                   → Progress dashboard
```

---

## 3. User Flows

### Flow A: First launch

- **Trigger:** User opens `http://localhost:3000` for the first time
- **Steps:**
  1. Home screen shows welcome + "Start Chapter 1" CTA
  2. User clicks → lands on Exercise 1-1 (or Chapter 1 intro if no exercises yet)
  3. Sidebar expands Part I › Chapter 1
- **Happy path:** User reads prompt, writes code, clicks Run, sees output
- **Error paths:**
  - No content extracted yet → show "Content loading" with link to PDF fallback
  - Python not available → banner: "Backend unavailable — check server"

### Flow B: Complete an exercise

- **Trigger:** User finishes code and clicks **Check Answer**
- **Steps:**
  1. Button shows spinner; editor is read-only during check
  2. Backend runs code against hidden tests
  3. Result banner appears above output panel
  4. On pass: ✅ banner, exercise marked complete in sidebar, optional confetti (subtle)
  5. On fail: ❌ banner with diff or hint; editor re-enabled
  6. User fixes code and retries, or clicks **Next exercise →**
- **Happy path:** Pass → checkmark in sidebar → navigate to next exercise
- **Error paths:**
  - Timeout → "Your code ran too long. Check for infinite loops."
  - Syntax error → show formatted traceback in output panel
  - Runtime error → show error with line highlight in editor
  - Server down → "Cannot check right now. Try Run to test locally."

### Flow C: Resume session

- **Trigger:** User reopens the app
- **Steps:**
  1. Home shows "Continue: Exercise 4-3 — Counting to Twenty"
  2. One click → exercise workspace with saved code restored
- **Happy path:** Code and scroll position restored in < 1 second
- **Error paths:**
  - Saved code corrupted → load starter template + toast warning

### Flow D: Browse course

- **Trigger:** User clicks sidebar chapter or exercise
- **Steps:**
  1. Current exercise auto-saves
  2. New content loads in workspace
  3. Breadcrumb updates
- **Happy path:** Instant switch between exercises in same chapter
- **Error paths:**
  - Unsaved changes → no modal for MVP (auto-save handles it)

### Flow E: Read chapter (no coding)

- **Trigger:** User clicks a reading section in sidebar (not an exercise)
- **Steps:**
  1. Chapter reader view shows formatted book text
  2. Inline links jump to related exercises
  3. "Try it" buttons open exercise workspace
- **Happy path:** Read → click exercise link → code
- **Error paths:** Section not yet extracted → show page number reference to PDF

---

## 4. Screen Specifications

### Screen 1: Home (Dashboard)

| Attribute | Spec |
|-----------|------|
| **Purpose** | Orient the learner; fastest path to resume |
| **Layout** | Centered card on neutral background; sidebar collapsed on mobile |

**Regions:**
- Header: App title + overall progress ring (e.g. 8%)
- Hero card: "Continue where you left off" with exercise name + **Resume** button
- Two columns: Part I progress bar, Part II progress bar (Part II locked/grayed in MVP)
- Footer link: View full progress

**States:**

| State | Behavior |
|-------|----------|
| Default | Shows resume card if progress exists; else "Start Chapter 1" |
| Loading | Skeleton placeholders for progress ring and bars |
| Empty | First-time welcome message + illustration |
| Error | "Could not load progress" + retry button |

**Interactions:**
- **Resume** → `/exercise/{last-id}`
- **Start Chapter 1** → `/exercise/1-1`
- Progress ring click → `/progress`

---

### Screen 2: Exercise Workspace (primary)

| Attribute | Spec |
|-----------|------|
| **Purpose** | Read prompt, write code, run, check — the core loop |
| **Layout** | Three-zone desktop layout (see diagram below) |

```
┌──────────────┬──────────────────────────────────────────────┐
│              │  Breadcrumb: Part I › Ch 2 › Exercise 2-1    │
│   SIDEBAR    ├──────────────────────┬───────────────────────┤
│   (240px)    │  INSTRUCTIONS (40%) │  CODE EDITOR (60%)    │
│              │  - Exercise title    │  - Line numbers       │
│   Course     │  - Prompt text       │  - Python highlight   │
│   tree       │  - Optional hint     │  - Auto-save badge    │
│              ├──────────────────────┴───────────────────────┤
│              │  TOOLBAR: [Run] [Check Answer] [Reset] [Hint]│
│              ├──────────────────────────────────────────────┤
│              │  OUTPUT PANEL                                │
│              │  - stdout / stderr / result banner           │
│              └──────────────────────────────────────────────┘
```

**States:**

| State | Behavior |
|-------|----------|
| Default | Prompt loaded, editor with saved or starter code, empty output |
| Running | Run button spinner; output shows "Running…" |
| Run success | Output shows stdout in monospace; stderr in red if present |
| Run error | Traceback formatted; error line highlighted in editor |
| Checking | Check button spinner; both buttons disabled |
| Check pass | Green banner: "✅ Correct! Great work." Sidebar checkmark updates |
| Check fail | Red banner: expected vs actual; hint button unlocks |
| Loading exercise | Skeleton for prompt + editor placeholder |
| Error loading | "Exercise not found" + link back to course |

**Interactions:**
- **Run** — execute code, show output only (no grading)
- **Check Answer** — run grader tests, show pass/fail
- **Reset** — confirm dialog → restore starter code
- **Hint** — reveal progressive hint (post-MVP: 3 levels)
- **← / →** arrows in toolbar — previous/next exercise in chapter
- Editor **Ctrl+Enter** — Run
- Editor **Ctrl+Shift+Enter** — Check

---

### Screen 3: Chapter Reader

| Attribute | Spec |
|-----------|------|
| **Purpose** | Read chapter content without coding distraction |
| **Layout** | Sidebar + centered reading column (max-width 720px) |

**Regions:**
- Chapter title + part badge
- Formatted prose (headings, code blocks, lists from book)
- Floating "Exercises in this chapter" panel (right on desktop, bottom on mobile)

**States:**

| State | Behavior |
|-------|----------|
| Default | Rendered markdown/HTML from extracted PDF text |
| Loading | Skeleton paragraphs |
| Partial | Banner: "Some sections still being imported" |
| Error | Fallback: "Open PDF page {n}" link |

**Interactions:**
- Click exercise chip → exercise workspace
- Code blocks in text are copyable but not editable here

---

### Screen 4: Progress Dashboard

| Attribute | Spec |
|-----------|------|
| **Purpose** | Motivation and orientation — what's done, what's next |
| **Layout** | Sidebar + grid of chapter cards |

**Regions:**
- Summary row: total exercises, completed, in-progress, remaining
- Chapter cards: title, progress bar, exercise checklist (collapsed by default)

**States:**

| State | Behavior |
|-------|----------|
| Default | All chapters listed with completion % |
| Empty | "No exercises completed yet — start Chapter 1" |
| Loading | Skeleton cards |

**Interactions:**
- Click incomplete exercise in checklist → exercise workspace
- Click "Next up" suggestion → next uncompleted exercise

---

### Screen 5: Sidebar (persistent component)

| Attribute | Spec |
|-----------|------|
| **Purpose** | Always-on course navigation |
| **Width** | 240px expanded; 56px collapsed (icon rail) |

**States:**

| State | Behavior |
|-------|----------|
| Expanded | Full tree with part/chapter/exercise labels |
| Collapsed | Icons only; hover tooltip shows label |
| Exercise complete | ✅ prefix on exercise row |
| Exercise current | Highlighted row + left accent bar (primary color) |
| Chapter complete | Subtle green dot on chapter header |
| Part II (MVP) | Grayed with "Coming soon" badge |

**Interactions:**
- Click part → expand/collapse
- Click chapter → expand exercises
- Click exercise → navigate (auto-save first)
- Toggle collapse button at bottom

---

## 5. Component Library

| Component | Variants | Usage |
|-----------|----------|-------|
| **Button** | primary, secondary, ghost, danger | Run (primary), Check (primary), Reset (ghost), Hint (secondary) |
| **ProgressRing** | sm, md, lg | Home dashboard, sidebar header |
| **ProgressBar** | default, striped | Chapter cards, part summaries |
| **CodeEditor** | default, readonly | Exercise workspace; Monaco-based |
| **OutputPanel** | empty, stdout, stderr, mixed | Below editor; monospace |
| **ResultBanner** | success, error, info, warning | Check results, system messages |
| **SidebarTree** | expanded, collapsed | Course navigation |
| **Breadcrumb** | default | Exercise workspace header |
| **ExerciseCard** | default, completed, current | Progress dashboard |
| **Badge** | complete, locked, coming-soon | Sidebar items, Part II |
| **Toast** | success, error, info | Auto-save confirmation, errors |
| **Spinner** | inline, overlay | Run/Check loading states |
| **ConfirmDialog** | default | Reset code confirmation |
| **HintPanel** | collapsed, expanded | Progressive hints (post-MVP) |
| **MarkdownRenderer** | prose | Chapter reader, instruction panel |

### Button hierarchy (exercise toolbar)

1. **Check Answer** — primary, filled (main CTA)
2. **Run** — secondary, outlined
3. **Hint** — ghost
4. **Reset** — ghost, danger on hover

---

## 6. Design Tokens

### Color palette

Inspired by Python branding — warm yellow accent on clean neutrals. Editor uses a dark theme; content areas use light theme.

| Token | Value | Usage |
|-------|-------|-------|
| `--color-primary` | `#3776AB` | Python blue — buttons, links, accents |
| `--color-primary-hover` | `#2D5F8A` | Button hover |
| `--color-accent` | `#FFD43B` | Python yellow — highlights, progress ring |
| `--color-success` | `#22C55E` | Check passed, completed exercises |
| `--color-error` | `#EF4444` | Failed check, stderr, tracebacks |
| `--color-warning` | `#F59E0B` | Hints, partial content warnings |
| `--color-surface` | `#FFFFFF` | Cards, instruction panel |
| `--color-surface-alt` | `#F8FAFC` | Page background |
| `--color-border` | `#E2E8F0` | Dividers, card borders |
| `--color-text` | `#1E293B` | Body text |
| `--color-text-muted` | `#64748B` | Secondary labels, breadcrumbs |
| `--color-editor-bg` | `#1E1E2E` | Code editor background |
| `--color-editor-text` | `#CDD6F4` | Code editor foreground |

### Typography

| Token | Value | Usage |
|-------|-------|-------|
| `--font-sans` | `Inter, system-ui, sans-serif` | UI text, instructions |
| `--font-mono` | `JetBrains Mono, Consolas, monospace` | Editor, output panel |
| `--text-xs` | 12px / 1.4 | Badges, metadata |
| `--text-sm` | 14px / 1.5 | Sidebar items, breadcrumbs |
| `--text-base` | 16px / 1.6 | Instruction body |
| `--text-lg` | 18px / 1.5 | Exercise titles |
| `--text-xl` | 24px / 1.3 | Chapter headings |
| `--text-2xl` | 30px / 1.2 | Page titles |
| `--font-weight-normal` | 400 | Body |
| `--font-weight-medium` | 500 | Sidebar, buttons |
| `--font-weight-bold` | 700 | Headings |

### Spacing (8px grid)

| Token | Value |
|-------|-------|
| `--space-1` | 4px |
| `--space-2` | 8px |
| `--space-3` | 12px |
| `--space-4` | 16px |
| `--space-6` | 24px |
| `--space-8` | 32px |
| `--space-12` | 48px |

### Other tokens

| Token | Value |
|-------|-------|
| `--radius-sm` | 4px |
| `--radius-md` | 8px |
| `--radius-lg` | 12px |
| `--shadow-sm` | `0 1px 2px rgba(0,0,0,0.05)` |
| `--shadow-md` | `0 4px 12px rgba(0,0,0,0.08)` |
| `--sidebar-width` | 240px |
| `--toolbar-height` | 48px |
| `--transition-fast` | 150ms ease |

---

## 7. Responsive Behavior

Desktop-first (Ahmed on Windows), but usable on tablet.

| Breakpoint | Width | Layout changes |
|------------|-------|----------------|
| **Desktop** | ≥ 1024px | Full 3-zone layout; sidebar expanded; instruction + editor side-by-side |
| **Tablet** | 768–1023px | Sidebar collapsible to overlay drawer; instruction above editor (stacked) |
| **Mobile** | < 768px | Bottom nav (Home, Course, Progress); sidebar as full-screen drawer; editor full width; output panel below editor (swipeable tabs: Code / Output) |

### Touch targets
- All buttons ≥ 44px height on mobile
- Sidebar items ≥ 44px row height
- Exercise prev/next arrows ≥ 44px

### Mobile-specific
- Sticky toolbar above keyboard when editor focused
- Run and Check as full-width buttons on mobile
- Collapse instruction panel to expandable "Instructions" accordion

---

## 8. Accessibility

**Target:** WCAG 2.1 AA

| Requirement | Implementation |
|-------------|----------------|
| Color contrast | All text ≥ 4.5:1; large text ≥ 3:1; verified on both light and dark editor |
| Keyboard navigation | Tab through sidebar → toolbar → editor; Enter/Space activate buttons |
| Focus indicators | 2px `--color-primary` outline on all interactive elements |
| Screen readers | `aria-label` on icon-only buttons; `aria-live="polite"` on output panel and result banner |
| Editor a11y | Monaco a11y mode enabled; line numbers announced on focus |
| Motion | Respect `prefers-reduced-motion` — disable confetti, reduce transitions |
| Error identification | Check failures announced via live region: "Incorrect. Expected output: …" |
| Skip link | "Skip to editor" link at top of exercise workspace |

### Semantic structure
- One `<h1>` per page (exercise title or page title)
- Sidebar uses `<nav aria-label="Course navigation">`
- Output panel uses `<pre aria-label="Program output">`