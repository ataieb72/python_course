#!/usr/bin/env pwsh
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

if (-not (Get-Command docker -ErrorAction SilentlyContinue)) {
    Write-Error "Docker is not installed. Install Docker Desktop or use scripts/deploy-prod.ps1"
}

$Port = if ($env:HOST_PORT) { $env:HOST_PORT } else { "8080" }
$env:HOST_PORT = $Port

Write-Host "Building and starting Docker stack on port $Port..." -ForegroundColor Cyan
docker compose up --build -d

Write-Host ""
Write-Host "  App:    http://localhost:$Port" -ForegroundColor Green
Write-Host "  Logs:   docker compose logs -f" -ForegroundColor Yellow
Write-Host "  Stop:   docker compose down" -ForegroundColor Yellow