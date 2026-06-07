---
name: backlog-regen
description: Regenerate stale backlogs by cross-referencing docs, code, API, and running app to find gaps exhaustively.
---

# Backlog Regeneration

Produce an exhaustive, gap-free backlog by comparing what docs say SHOULD exist against what ACTUALLY exists in code, tests, API, and UI.

## When to Use
- After major doc rewrites that made the backlog stale
- After extended development without backlog updates
- Periodically as a health check
- When switching development phases

## Sources of Truth (check ALL)

| # | Source | What It Reveals |
|---|--------|-----------------|
| 1 | PRD | Features, user stories, acceptance criteria |
| 2 | Product Design | Screens, flows, states |
| 3 | Technical Design | Endpoints, data model |
| 4 | API Reference | Endpoint specs |
| 5 | Database Schema | Tables, columns |
| 6 | Backend Code | Controllers, services, models |
| 7 | Frontend Code | Pages, components, routes |
| 8 | Tests | Coverage, tested behaviors |
| 9 | Running API | Actual responses |
| 10 | Running UI | Actual behavior |
| 11 | Git History | Recent changes |
| 12 | E2E Tests | Journey coverage |

## Process (per feature)

1. **Extract requirements** from docs → checklist of every testable requirement
2. **Verify backend** — controllers, services, models exist; hit endpoints; check responses
3. **Verify frontend** — pages, components exist; navigate UI; check states
4. **Verify tests** — unit, integration, E2E coverage
5. **Compare** — gaps between docs and reality → generate tasks

## Gap Severity

| Level | Description |
|-------|-------------|
| 🔴 Missing | In spec, not implemented |
| 🟡 Partial | Partially implemented |
| 🟢 Mismatch | Implemented but doesn't match spec |
| 🔵 Untested | Implemented, no tests |
| ⚪ Undocumented | Implemented, not in docs |

## Output
- Updated epic files in `docs/backlog/epics/`
- Updated dashboard in `docs/backlog/README.md`
- Gap analysis report
