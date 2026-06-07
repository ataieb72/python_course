#!/usr/bin/env pwsh
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
$Port = if ($env:PORT) { $env:PORT } else { "8080" }

Write-Host "Building frontend..." -ForegroundColor Cyan
Set-Location "$Root\frontend"
if (-not (Test-Path node_modules)) { npm install }
npm run build

Write-Host "Starting production server on port $Port..." -ForegroundColor Cyan
Set-Location "$Root\backend"
pip install -q -r requirements.txt

$env:SERVE_STATIC = "true"
$env:HOST = "0.0.0.0"
$env:PORT = $Port
$env:CORS_ORIGINS = "http://localhost:$Port,http://127.0.0.1:$Port"

Write-Host ""
Write-Host "  App:    http://localhost:$Port" -ForegroundColor Green
Write-Host "  Health: http://localhost:$Port/health" -ForegroundColor Green
Write-Host "  API:    http://localhost:$Port/api/v1/course" -ForegroundColor Green
Write-Host ""

python -m uvicorn app.main:app --host $env:HOST --port $Port