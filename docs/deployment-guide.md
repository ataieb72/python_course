# Python Crash Course — Deployment Guide

## Overview

Production runs as a **single process**: FastAPI serves the REST API and the built React SPA from one port. Set `SERVE_STATIC=true` so `backend/app/main.py` mounts `frontend/dist` and handles SPA client-side routing.

| Mode | Ports | Command |
|------|-------|---------|
| Development | 5173 (Vite) + 8000 (API) | `.\scripts\start.ps1` |
| Production (local) | 8080 | `.\scripts\deploy-prod.ps1` |
| Production (Docker) | 8080 | `.\scripts\deploy-docker.ps1` |
| Production (Render) | 8080 (platform-assigned) | Blueprint `render.yaml` |

## Prerequisites

- Python 3.13+
- Node.js 20+ and npm
- For Docker: Docker Desktop
- For Render: GitHub repo + [Render](https://render.com) account

## Environment Variables

Copy `.env.example` to `.env` for local overrides (optional — scripts set production values).

| Variable | Default (dev) | Production |
|----------|---------------|------------|
| `SERVE_STATIC` | `false` | `true` |
| `HOST` | `127.0.0.1` | `0.0.0.0` |
| `PORT` | `8000` | `8080` |
| `CORS_ORIGINS` | `http://localhost:5173,...` | Your app origin(s) |
| `EXECUTION_TIMEOUT_SEC` | `5` | `5` |

`CORS_ORIGINS` accepts comma-separated URLs or a JSON array:

```env
CORS_ORIGINS=http://localhost:8080,http://127.0.0.1:8080
# or
CORS_ORIGINS=["https://python-crash-course.onrender.com"]
```

On Render, set `CORS_ORIGINS` in the dashboard to your public URL (e.g. `https://python-crash-course.onrender.com`).

## Local Production

Builds the frontend, installs backend deps, and starts uvicorn with static serving:

```powershell
cd "C:\Users\ahmed\Desktop\Python Course"
.\scripts\deploy-prod.ps1
```

Verify:

- App: http://localhost:8080
- Health: http://localhost:8080/health
- API: http://localhost:8080/api/v1/course (179 exercises)
- SPA routes: `/chapter/1`, `/exercise/2-1`

Progress and saved code persist in `data/app.db` (SQLite). Back up the `data/` folder before redeploying if you care about learner progress.

## Docker

Requires Docker Desktop:

```powershell
.\scripts\deploy-docker.ps1
# optional custom host port
$env:HOST_PORT = "9090"; .\scripts\deploy-docker.ps1
```

The image is multi-stage: Node builds `frontend/dist`, Python 3.13 slim runs uvicorn. A named volume `app-data` mounts at `/app/data` for SQLite persistence.

```powershell
docker compose logs -f    # tail logs
docker compose down       # stop
```

## Deploy to Render

1. Push the project to a GitHub repository (see **Git setup** below).
2. In Render: **New → Blueprint** and connect the repo. Render reads `render.yaml`.
3. After deploy, open the service → **Environment** → set `CORS_ORIGINS` to your Render URL.
4. The free plan includes a 1 GB disk at `/app/data` for SQLite.

Health check path: `/health` (configured in `render.yaml`).

## Git Setup (first time)

The project is ready for Git; `data/`, `frontend/dist`, and `.env` are ignored.

```powershell
cd "C:\Users\ahmed\Desktop\Python Course"
git init
git add .
git commit -m "Initial commit — Python Crash Course web app"
git remote add origin https://github.com/YOUR_USER/python-crash-course.git
git push -u origin main
```

Then connect the repo in Render for one-click deploys on push.

## CI/CD

Not configured yet. Recommended pipeline on push:

1. `cd frontend && npm ci && npm test && npm run build`
2. `cd backend && pip install -r requirements.txt && pytest`
3. Deploy via Render auto-deploy or `docker compose up --build`

## Monitoring

- **Health:** `GET /health` and `GET /api/v1/health` return `{"status":"ok"}`.
- **Logs:** uvicorn stdout locally; `docker compose logs` in Docker; Render dashboard for cloud.
- **Disk:** Watch `data/app.db` size on long-running instances.

## Troubleshooting

| Symptom | Fix |
|---------|-----|
| Blank page at `/` | Run `npm run build` in `frontend/`; confirm `SERVE_STATIC=true` |
| CORS errors in browser | Set `CORS_ORIGINS` to the exact origin (scheme + host + port) |
| `SettingsError` on `cors_origins` | Use comma-separated URLs or JSON array (see above) |
| Port in use | Set `$env:PORT = "9090"` before `deploy-prod.ps1` |
| Docker not found | Install Docker Desktop or use `deploy-prod.ps1` instead |