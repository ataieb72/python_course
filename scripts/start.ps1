#!/usr/bin/env pwsh
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot

Write-Host "Starting Python Crash Course dev servers..." -ForegroundColor Cyan

$backendCmd = "Set-Location '$Root\backend'; pip install -q -r requirements.txt; python -m uvicorn app.main:app --reload --port 8000"
$frontendCmd = "Set-Location '$Root\frontend'; if (-not (Test-Path node_modules)) { npm install }; npm run dev"

Start-Process pwsh -ArgumentList "-NoExit", "-Command", $backendCmd
Start-Sleep -Seconds 1
Start-Process pwsh -ArgumentList "-NoExit", "-Command", $frontendCmd

Write-Host ""
Write-Host "  Frontend:  http://localhost:5173" -ForegroundColor Green
Write-Host "  Backend:   http://localhost:8000" -ForegroundColor Green
Write-Host "  API docs:  http://localhost:8000/docs" -ForegroundColor Green
Write-Host ""
Write-Host "Two terminal windows opened. Close them to stop the servers." -ForegroundColor Yellow