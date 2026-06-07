---
name: red-team
description: Adversarial security testing — attack surface mapping, auth bypass, injection testing, business logic flaws, and information disclosure.
---

# Red Team — Adversarial Security Testing

Actively try to break the application's security. Find vulnerabilities that defensive coding and audits miss.

## When to Run
- Before production launch
- After adding authentication/authorization
- After adding new user input handling
- Periodically (quarterly recommended)

## Protocol

### Phase 1: Reconnaissance — Map Attack Surface

1. **Enumerate all API endpoints** — methods, paths, auth requirements
2. **Identify all user inputs** — forms, query params, headers, file uploads
3. **Map data flows** — what user data goes where, who can access what
4. **List external integrations** — third-party APIs, webhooks
5. **Check exposed information** — error messages, headers, debug endpoints

Output: Attack surface inventory table.

### Phase 2: Authentication Attacks

| Test | How | Severity if Found |
|------|-----|-------------------|
| Unauthenticated access | Call protected endpoints without token | 🔴 Critical |
| IDOR (access other user's data) | Change user ID in requests | 🔴 Critical |
| Privilege escalation | Access admin endpoints as regular user | 🔴 Critical |
| Token manipulation | Send expired/forged/empty tokens | 🔴 Critical |
| Brute force | Rapid login attempts without rate limiting | 🟡 Warning |
| Session fixation | Reuse tokens across users | 🔴 Critical |

### Phase 3: Injection Attacks

| Test | Payload Examples | Target |
|------|-----------------|--------|
| SQL Injection | `'; DROP TABLE--`, `1 OR 1=1` | All text inputs, query params |
| XSS (Stored) | `<script>alert(1)</script>` | Text fields saved to DB |
| XSS (Reflected) | `<img onerror=alert(1)>` | Search params, error messages |
| Command Injection | `; ls -la`, `| cat /etc/passwd` | Any server-side processing |
| Path Traversal | `../../etc/passwd`, `..\..\web.config` | File operations |
| Mass Assignment | Send extra fields: `{"role":"admin"}` | API request bodies |

### Phase 4: Business Logic Flaws

| Test | What to Try |
|------|-------------|
| Negative values | Set quantity/price/amount to negative |
| Skip required steps | Jump to final step URL directly |
| State manipulation | Edit closed/completed items |
| Race conditions | Double-submit forms rapidly |
| Boundary abuse | Max-length inputs, huge payloads |
| Enum guessing | Sequential IDs to access resources |

### Phase 5: Information Disclosure

| Test | What to Look For |
|------|-----------------|
| Error messages | Stack traces, internal paths, DB details |
| Debug endpoints | `/debug`, `/swagger` (in production) |
| API responses | Unnecessary fields (password hashes, internal IDs) |
| HTTP headers | Server version, framework name |
| Source maps | `.map` files accessible in production |
| Directory listing | Browse `/api/`, `/static/` |

### Phase 6: Dependency Vulnerabilities

1. Run `npm audit` / `dotnet list package --vulnerable` / `pip-audit`
2. Check for known CVEs in dependencies
3. Verify no outdated packages with critical vulnerabilities

---

## Report Format

```markdown
# Red Team Report — {Date}

## Summary
- **Endpoints tested**: {n}
- **Vulnerabilities found**: {n} (critical: {n}, high: {n}, medium: {n})
- **Overall risk**: HIGH / MEDIUM / LOW

## Findings

### VULN-1: {Title} 🔴 Critical
- **Category**: Authentication / Injection / Logic / Disclosure
- **Endpoint**: `POST /api/v1/users`
- **Steps to Reproduce**:
  1. Send request with...
  2. Observe...
- **Impact**: [what an attacker can do]
- **Evidence**: [screenshot / response body]
- **Remediation**: [specific fix]

## Remediation Priority
1. {Fix VULN-1 first because...}
2. ...
```

## Rules
1. **Test in dev/staging only** — never attack production
2. **Document everything** — steps, evidence, impact
3. **Severity based on impact** — not just "it's possible" but "what damage"
4. **Remediation included** — every finding has a fix recommendation
5. **Re-test after fixes** — verify vulnerabilities are actually patched
