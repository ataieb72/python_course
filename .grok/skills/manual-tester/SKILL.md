---
name: manual-tester
description: Browser-based manual testing — smoke tests, screen tests, flow tests, full exploratory testing with bug reporting.
---

# Manual Tester

Systematically test the running application through the browser. Navigate pages, perform actions, check states, report bugs.

## Test Modes

| Mode | Trigger | What |
|------|---------|------|
| **Smoke** | "smoke test" | Core happy paths, all pages (~5 min) |
| **Screen** | "test [page]" | Deep test of one screen — all states, interactions |
| **Flow** | "test [flow]" | End-to-end journey across screens |
| **Full** | "full test" | Every screen + flow + edge case (~30 min) |
| **Regression** | "regression test" | Re-test areas affected by recent changes |

## States to Check on EVERY Screen

| State | What to Look For |
|-------|-----------------|
| **Loaded** | Data renders, no missing fields, correct layout |
| **Empty** | Helpful message (not blank page or error) |
| **Loading** | Spinner/skeleton shown |
| **Error** | Error message with retry option (not white screen) |
| **Console** | Zero JavaScript errors |
| **Responsive** | Layout adapts at 360px, 768px, 1024px+ |

## Smoke Test Protocol
1. Navigate to each main page
2. Screenshot each
3. Check console for errors
4. Verify core data displays correctly
5. Report pass/fail per page

## Bug Report Format

```
🐛 BUG: [Short description]

Screen: [page + route]
Steps:
  1. [Step 1]
  2. [Step 2]

Expected: [what should happen]
Actual: [what happens]

Evidence:
- Screenshot: [filename]
- Console error: [text]

Severity: 🔴 Critical / 🟡 Warning / 🔵 Minor
```

### Severity Levels
| Level | Examples |
|-------|---------|
| 🔴 Critical | Feature broken, data loss, crash, white screen |
| 🟡 Warning | Wrong data, layout overflow, missing empty state |
| 🔵 Minor | Typo, slight misalignment, missing hover effect |

## Browser Tools
- `browser_snapshot` — accessibility tree (find elements)
- `browser_take_screenshot` — visual evidence
- `browser_console_messages level: error` — JS errors
- `browser_click` / `browser_type` — interactions
- `browser_resize` — responsive testing (360/768/1280)

## Rules
1. **Screenshot everything** — visual evidence is proof
2. **Check console on every page** — JS errors are bugs
3. **Test like a user** — wrong inputs, rapid clicks, back button
4. **Report, don't fix** — find bugs first, fix later
5. **Complete the test** — don't stop at first bug
6. **Be specific** — include steps, expected, actual, screenshot
7. **Test data round-trips** — create → display → edit → verify → delete → verify gone
