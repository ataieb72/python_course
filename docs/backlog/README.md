# Python Crash Course Web App — Status Dashboard

| Metric | Count |
|--------|-------|
| Total tasks | 57 |
| ⬚ Ready | 0 |
| 🔄 In Progress | 0 |
| ✅ Done | 57 |
| 🚫 Blocked | 0 |

## Epics

| Epic | Status | Done |
|------|--------|------|
| F1 Project Foundation | ✅ Complete | 4/4 |
| F2 Backend Core | ✅ Complete | 5/5 |
| F3 Frontend Shell | ✅ Complete | 6/6 |
| F4 Exercise Workspace | ✅ Complete | 6/6 |
| F5 Code Execution | ✅ Complete | 5/5 |
| F6 Grading & Progress | ✅ Complete | 6/6 |
| F7 Content Pipeline | ✅ Complete | 3/3 |
| F8 Progress Dashboard | ✅ Complete | 4/4 |
| F9 Scale Content (Part I) | ✅ Complete | 6/6 |
| F10 Chapter Reader UX | ✅ Complete | 3/3 |
| F11 Progressive Hints | ✅ Complete | 3/3 |
| F12 Part II Content | ✅ Complete | 3/3 |
| F13 Production Deploy | ✅ Complete | 3/3 |

## Current Focus

**Full stack complete and deployable.** 179 exercises, hints, chapter readers, single-port production.

## Ready Tasks

None — MVP + post-MVP + deploy complete.

## Recently Completed

- **F13 Deploy** — static SPA serving, Docker, Render blueprint, `deploy-prod.ps1`
- **Production verified** — http://localhost:8080 (health, API, SPA routes)
- **CORS fix** — comma-separated `CORS_ORIGINS` in pydantic-settings

## Tests

- Backend: 82 passing
- Frontend: 34 passing

## Run the app

**Development:**
```powershell
.\scripts\start.ps1
```
Open http://localhost:5173

**Production (local):**
```powershell
.\scripts\deploy-prod.ps1
```
Open http://localhost:8080

**Cloud:** Push to GitHub → Render Blueprint (`render.yaml`). See `docs/deployment-guide.md`.