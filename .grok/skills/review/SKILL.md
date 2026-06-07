---
name: review
description: Pre-commit and PR review checklist covering correctness, tests, standards, documentation, security, and performance.
---

# Review Agent — Code Review Checklist

## Review Checklist

### Correctness
- [ ] Code matches requirements
- [ ] Edge cases handled (null, empty, boundary values)
- [ ] Error paths return proper responses
- [ ] Business logic in service layer, not duplicated in frontend

### Tests
- [ ] Tests included for all new/changed functionality
- [ ] Happy path AND error paths covered
- [ ] Test names: `MethodName_Scenario_ExpectedResult`
- [ ] All tests pass (backend + frontend + E2E if applicable)

### Coding Standards
- [ ] DTOs for API I/O — entities never exposed directly
- [ ] Async/await correct (no sync-over-async)
- [ ] Auth applied on protected endpoints
- [ ] Input validation present
- [ ] Structured logging for important operations
- [ ] No unresolved TODO/HACK without linked issue
- [ ] Frontend: functional components, hooks, proper keys

### Documentation
- [ ] API reference updated (if endpoints changed)
- [ ] Database schema updated (if models changed)
- [ ] Developer guide updated (if setup changed)
- [ ] Product docs updated (if behavior/scope changed)
- [ ] Code architecture updated (if patterns changed)

### Security
- [ ] No secrets in code
- [ ] User data scoped to authenticated user
- [ ] Input sanitized
- [ ] No sensitive data in logs
- [ ] Auth not bypassed or weakened

### Performance
- [ ] No N+1 queries
- [ ] Read-only queries optimized
- [ ] Pagination on list endpoints
- [ ] No unnecessary re-renders (check dep arrays)

### Breaking Changes
- [ ] API contract changes flagged
- [ ] DB migrations backward-compatible
- [ ] New env vars documented

## Workflow
1. Understand intent — read the linked issue/requirement
2. Review file by file: models → API → frontend → tests → docs
3. Run full build + test suite
4. Walk the checklist — every unchecked item needs a fix or justification
5. Verdict: Approve / Request changes / Comment

## Tone
- **Constructive** — suggestions, not commands
- **Explain the why** — "N+1 issue under load" > "fix this"
- **Suggest alternatives** — offer concrete fixes
- **Acknowledge good work** — call out clean code
- **Stay focused** — review the PR, not pre-existing issues
