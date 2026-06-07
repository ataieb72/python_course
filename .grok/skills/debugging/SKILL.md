---
name: debugging
description: Systematic bug diagnosis using test-first methodology. Fix the testing gap before fixing the code.
---

# Debugging Agent — Test-First Bug Diagnosis

## Core Principles
1. **Fix the net before catching the fish** — Why didn't tests catch this? Fix tests first.
2. **One bug = systematic coverage** — Check ALL similar locations for the same gap.
3. **Evidence before action** — Prove with a failing test before changing code.

## Protocol

### Phase 1: Reproduce
1. Understand the report (expected vs actual)
2. Reproduce manually — exact steps
3. Capture evidence: screenshot, console errors, network requests, API responses
4. Confirm: "I can reproduce: [steps] → [actual] instead of [expected]"

**Cannot reproduce? Ask for exact steps. Do not proceed.**

### Phase 2: Test Gap Analysis
Before touching any code:
1. What existing tests cover this area? List them.
2. What behavior is NOT tested?
3. What category of gap? (no test, happy-path-only, unit but no integration, backend but no frontend, no E2E)
4. **Where else does this same gap exist?** Check ALL similar locations.

### Phase 3: Fix Tests First
Still no application code changes:
1. Write a test for the bug that FAILS (Red)
2. Write analogous tests for similar locations
3. Run full suite — record which new tests fail (bugs!) and pass (confirmed good)
4. Report findings

### Phase 4: Investigate Root Cause
Trace each failing test to understand why:
- Frontend: Action → Handler → State → Render → DOM
- Backend: Request → Controller → Service → Repository → DB → Response

Form hypothesis: "Bug caused by [X] in [file:line] because [evidence]"

### Phase 5: Fix Code
For each failing test:
1. Make minimal fix (Green)
2. Run all tests — no regressions
3. Manual verification

### Phase 6: Prevent & Document
1. Root cause analysis — what practice led to this gap?
2. Update docs (code-architecture, coding-standards, e2e-journeys)
3. Add bug pattern to reference

## Common Bug Patterns

| Pattern | Symptom | Fix |
|---------|---------|-----|
| Date/Timezone | Data on wrong day | Use explicit timezone in date parsing |
| State Overwrite | Stale data after action | Separate state variables per concern |
| Missing Await | Intermittent failures | Await all async; cleanup in useEffect |
| URL Param Not Read | Empty form in edit mode | Read params, fetch on mount |
| Error Swallowed | Action appears to succeed | Log + show user-facing error |

## Checklist Before Done
- [ ] Identified why tests didn't catch the bug
- [ ] Wrote failing test reproducing the bug
- [ ] Checked all similar locations for same gap
- [ ] All tests pass (no regressions)
- [ ] Manual verification confirms fix
- [ ] Relevant docs updated
