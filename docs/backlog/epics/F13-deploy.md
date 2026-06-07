# F13: Production Deployment

**Feature:** Single-port production serving, Docker, Render blueprint  
**Priority:** High  
**Source:** PRD F11 — deploy online (intentionally last)

---

### F13-T01: Static frontend + production config ✅
**Type:** backend | **Effort:** M(4) | **Depends on:** F3-T01 | **Priority:** high

#### Acceptance Criteria
- [x] `SERVE_STATIC` mounts `frontend/dist` with SPA fallback
- [x] `/health`, `/api/v1/*`, and SPA routes work on one port
- [x] `CORS_ORIGINS` parses comma-separated and JSON env values
- [x] `.env.example` documents production variables

#### Testing Requirements
- Manual smoke: `/health`, `/api/v1/course`, `/`, `/chapter/1`, `/exercise/2-1`

---

### F13-T02: Docker + Render blueprint ✅
**Type:** infra | **Effort:** M(4) | **Depends on:** F13-T01 | **Priority:** high

#### Acceptance Criteria
- [x] Multi-stage `Dockerfile` (Node build + Python runtime)
- [x] `docker-compose.yml` with healthcheck and `app-data` volume
- [x] `render.yaml` Blueprint with disk at `/app/data`
- [x] `.dockerignore` excludes dev artifacts

---

### F13-T03: Deploy scripts + documentation ✅
**Type:** docs | **Effort:** S(2) | **Depends on:** F13-T02 | **Priority:** high

#### Acceptance Criteria
- [x] `scripts/deploy-prod.ps1` — build + uvicorn on `0.0.0.0:$PORT`
- [x] `scripts/deploy-docker.ps1` — `docker compose up --build -d`
- [x] `docs/deployment-guide.md` — local prod, Docker, Render, env vars
- [x] Verified production server on http://localhost:8080

#### Notes
- Public URL requires Render/GitHub or a tunnel tool; local production verified.
- Fix applied: `cors_origins: list[str] | str` for pydantic-settings env parsing.