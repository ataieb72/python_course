---
name: coding-standards
description: Conventions, TDD workflow, pre-commit verification, and quality gates for all code changes. Adapt to your project's tech stack.
---

# Coding Standards

Follow these standards when implementing features, fixing bugs, or refactoring code.

## Test-Driven Development (TDD) — MANDATORY

**Red-Green-Refactor cycle:**
1. **Red** — Write a failing test describing desired behavior
2. **Green** — Write minimum code to pass the test
3. **Refactor** — Clean up while keeping tests green

**What to test first (in order):**
- Backend service methods → unit tests with mocked dependencies
- API endpoints → integration tests
- Frontend hooks/services → unit tests with mocked API
- Frontend components → render + interaction tests

## Pre-Commit Verification — MANDATORY

Run ALL checks before every commit:
1. **Build** — must succeed with zero errors
2. **Lint** — zero warnings treated as errors
3. **Tests** — all unit/integration tests pass
4. **E2E** — if UI or API behavior changed
5. **Manual check** — for UI changes, navigate in browser
6. **Docs** — relevant documentation updated

## Architecture Patterns

### Backend
- **Controller → Service → Data Access** — thin controllers, business logic in services
- **DTOs** — never expose database entities directly; separate request/response DTOs
- **Async/await** — for all I/O; never `.Result` or `.Wait()`
- **Validation** — at the API boundary; return 400 with details
- **Error handling** — standard error format (ProblemDetails/RFC 7807); global exception handler
- **Auth** — extract user from token, scope all data to authenticated user
- **Logging** — structured logging with message templates

### Frontend
- **Functional components** only; hooks for reusable logic
- **Strict typing** — no `any`; explicit return types on exports
- **API client layer** — centralized HTTP with auth injection
- **State management** — local for UI, context for global, server-state for API data
- **Accessible queries** — query by role/label/text, not CSS selectors

## Database
- Code-first migrations; descriptive names
- Timestamps on every entity (`CreatedAt`, `UpdatedAt`)
- Explicit relationships and cascade behavior

## Documentation — Update With Every Commit

| Change | Update |
|--------|--------|
| New/changed endpoint | `docs/api-reference.md` |
| New/changed model | `docs/database-schema.md` |
| New setup step | `docs/developer-guide.md` |
| User-facing feature | `docs/user-guide.md` |
| Architecture decision | `docs/adr/` |
| Behavior change | `docs/prd.md`, `docs/product-design.md`, `docs/technical-design.md` |
| New code pattern | `docs/code-architecture.md` |

## Git Conventions
- Branch: `feature/`, `bugfix/`, `chore/`
- Commits: Conventional format — `type(scope): description`
- One logical change per commit; reference issue numbers

## Security
- Never log tokens, passwords, PII
- Never commit secrets — use env vars or vaults
- Parameterized queries; validate all input
- HTTPS in production; CORS for known origins only
