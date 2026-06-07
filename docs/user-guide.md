# Python Crash Course — User Guide

## Welcome

This app is an interactive companion for *Python Crash Course* by Eric Matthes. Read chapter material, write Python in your browser, run code, and check your answers — with progress saved on your computer.

## Getting Started

1. Open PowerShell and run:

```powershell
cd "C:\Users\ahmed\Desktop\Python Course"
.\scripts\start.ps1
```

2. Open http://localhost:5173 in your browser.
3. Click **Read Chapter 1** on the home page, or expand a chapter in the sidebar.

## Navigating the Course

| Area | What it does |
|------|----------------|
| **Sidebar** | Part I and Part II chapters — **Read chapter** plus exercises. ✅ marks completed work. |
| **Home** | Resume your last exercise, or **Read Chapter 1** to start with the lesson. |
| **Chapter pages** | Read extracted book text and jump to exercises via the list at the bottom. |
| **Exercise workspace** | Prompt, editor, Run, Check Answer, and output. |
| **Progress** | Summary stats, next exercise, and per-chapter checklists. |

## Completing an Exercise

1. Read the prompt on the left.
2. Write Python in the editor (your work auto-saves).
3. Click **Run** (or press Ctrl+Enter) to test without grading.
4. Click **Check Answer** (or Ctrl+Shift+Enter) when ready.
5. A green banner means success; your sidebar checkmark updates.
6. Use **← / →** in the toolbar to move between exercises in the same chapter.

## Hints (3 levels)

After a failed **Check Answer**, the **Hint** button unlocks.

1. Click **Hint** to reveal **level 1** (a gentle nudge).
2. Click **Reveal next hint** for **level 2** (approach and structure).
3. Click again for **level 3** (near-solution guidance).

Hints reset when you pass, reset code, or switch exercises. Levels stay hidden until you fail a check.

## Tracking Progress

Open **Progress** from the home page or sidebar to see:

- Total completed vs remaining exercises
- **Next up** — links to your first incomplete exercise
- Per-chapter cards with expandable exercise checklists

## Troubleshooting

| Problem | What to try |
|---------|-------------|
| Page won’t load | Ensure `.\scripts\start.ps1` is running (backend + frontend). |
| Run/Check hangs | Backend may be down — restart `start.ps1`. |
| Check always fails | Click **Run** first to see errors; use **Hint** after a failed check. |
| Lost code | Code auto-saves; reload the exercise to restore your draft. |

## FAQ

**Do I need internet?** No — everything runs locally on your PC.

**Does Check mark me complete automatically?** Yes, a passing check marks the exercise done.

**Can I reset my code?** Yes — click **Reset** to return to the starter template (with confirmation).