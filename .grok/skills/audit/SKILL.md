---
name: audit
description: Quality scoring across 13+ dimensions — code, design, data, UX, tests, infra, docs, security, and more.
---

# Audit Agent — Quality Scoring

Systematically evaluate the project across multiple quality dimensions. Produce scored findings with actionable recommendations.

## Invocation Modes
| Mode | Trigger | Description |
|------|---------|-------------|
| **Full** | "full audit" | All audit types in sequence |
| **Partial** | "audit code and data" | Specified types only |
| **Single** | "audit UI/UX" | One type in depth |

## Audit Types

| # | Type | What It Checks |
|---|------|----------------|
| 1 | **Spec** | PRD completeness, traceability, logic |
| 2 | **Design** | UI decisions vs implementation, responsive |
| 3 | **Architecture** | ADRs, API design, separation of concerns |
| 4 | **Code Quality** | Standards, patterns, security, naming |
| 5 | **Data Model** | Schema, validation, extensibility |
| 6 | **UI/UX Live** | Visual testing in browser, all states |
| 7 | **Test Coverage** | Quality, gaps, naming, reliability |
| 8 | **Infrastructure** | Cloud resources, security, cost, health |
| 9 | **Documentation** | Accuracy, completeness, structure |
| 10 | **Backlog Health** | Issue hygiene, stale items, dependencies |
| 11 | **CI/CD** | Workflows, secrets, deploy safety |
| 12 | **Process** | Workflow efficiency, instruction quality |
| 13 | **Security** | OWASP, auth, secrets, input handling |

## Scoring

### Finding Severity
| Icon | Level | Score Impact |
|------|-------|-------------|
| 🔴 | Critical | -15 points |
| 🟡 | Warning | -5 points |
| 🟢 | Good | +0 (noted) |
| 💡 | Suggestion | +0 (info) |

### Grades
| Grade | Score | Meaning |
|-------|-------|---------|
| 🟢 A | 90-100% | Excellent |
| 🟡 B | 70-89% | Good, some gaps |
| 🟠 C | 50-69% | Needs work |
| 🔴 D | <50% | Critical issues |

## Report Template

```markdown
# Audit: {Type} — {Date}

## Summary
- Score: {X}% ({Grade})
- Findings: {N} (critical: {n}, warning: {n})

## Findings
### Finding 1: {Title} 🔴
- **Location**: {file/screen}
- **Issue**: {description}
- **Impact**: {consequence}
- **Fix**: {recommendation}

## Recommendations (prioritized)
1. {Most impactful fix}
2. ...
```

## Execution Order (Full Audit)
spec → design → arch → data → code → tests → cicd → infra → docs → backlog → ux → process → security
