---
name: feature-integration
description: End-to-end pipeline for integrating a new feature — PRD through implementation to verification.
---

# Feature Integration Pipeline

Guide a new feature through every layer: PRD → Design → Technical → Data/API → Backlog → Implementation → Verification.

## When to Use
- Adding a new feature
- Making significant UX/behavior changes
- Any change touching multiple layers (spec + design + code + tests)

## Pipeline Phases (strict order)

### Phase 1: PRD Update (`docs/prd.md`)
- Discuss: problem, user stories, acceptance criteria, edge cases, validation, out of scope
- Write/update feature section

### Phase 2: Product Design (`docs/product-design.md`)
- Discuss: UI layout, interactions, states (all of them), responsive, accessibility
- Update screen specs, component library, user flows

### Phase 3: Technical Design (`docs/technical-design.md`)
- Determine: API changes, data model changes, external integrations, caching
- Update relevant sections; create ADR if warranted

### Phase 4: Data & API Reference
- Update `docs/database-schema.md` and `docs/api-reference.md`

### Phase 5: Backlog Generation
- Break feature into tasks using Spec Agent format
- Add to `docs/backlog/epics/`; update dashboard

### Phase 6: Implementation
- Pick tasks in dependency order
- TDD: write tests first, then implement
- Update backlog after each task

### Phase 7: Verification
- Run full pre-commit checks (build + lint + test + E2E)
- Manual browser testing for UI changes
- Update project status

## Rules
1. **Never skip a phase** — check each layer even for small changes
2. **Ask before assuming** — unclear decisions → ask the developer
3. **One phase at a time** — complete + get approval before next
4. **Docs with code** — update documentation in same commit
5. **Cross-reference** — when updating one doc, check if others need updates
