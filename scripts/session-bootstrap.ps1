#!/usr/bin/env pwsh
param([switch]$SkipBuild)

Write-Host "========================================" -ForegroundColor Cyan
Write-Host " Python Course Session Bootstrap"
Write-Host "========================================" -ForegroundColor Cyan

# Recent commits
Write-Host "## Recent Commits" -ForegroundColor Yellow
if (Get-Command git -ErrorAction SilentlyContinue) {
    if (Test-Path ".git") {
        git --no-pager log --oneline -10 2>$null
        if ($LASTEXITCODE -ne 0) { Write-Host "  (no commits yet)" }
    } else {
        Write-Host "  (not a git repository)"
    }
} else {
    Write-Host "  (git not installed)"
}

# Uncommitted changes
Write-Host "`n## Uncommitted Changes" -ForegroundColor Yellow
if ((Get-Command git -ErrorAction SilentlyContinue) -and (Test-Path ".git")) {
    git --no-pager status --short 2>$null
    if (-not $?) { Write-Host "  (none)" }
} else {
    Write-Host "  (n/a)"
}

# Task status from epic files
Write-Host "`n## Task Status (from epic files)" -ForegroundColor Yellow
$epicDir = "docs/backlog/epics"
if (Test-Path $epicDir) {
    $epics = Get-ChildItem "$epicDir/*.md" -ErrorAction SilentlyContinue
    if ($epics) {
        $epics | ForEach-Object {
            $content = Get-Content $_.FullName -Raw
            $ready = ([regex]::Matches($content, '⬚')).Count
            $blocked = ([regex]::Matches($content, '🚫')).Count
            $progress = ([regex]::Matches($content, '🔄')).Count
            $done = ([regex]::Matches($content, '✅')).Count
            $total = $ready + $blocked + $progress + $done
            $name = $_.BaseName
            Write-Host "  $name  ⬚:$ready  🚫:$blocked  🔄:$progress  ✅:$done  ($total tasks)"
        }
    } else {
        Write-Host "  (no epics yet — run /product-writer then /spec-agent)"
    }
}

# Build check (unless skipped)
if (-not $SkipBuild) {
    Write-Host "`n## Test Check" -ForegroundColor Yellow
    if (Get-Command pytest -ErrorAction SilentlyContinue) {
        pytest -q 2>&1
        if ($LASTEXITCODE -eq 0) {
            Write-Host "  ✅ pytest passed" -ForegroundColor Green
        } else {
            Write-Host "  ❌ pytest failed" -ForegroundColor Red
        }
    } else {
        Write-Host "  (pytest not installed — run: pip install -r requirements.txt)"
    }
}

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host " Bootstrap complete. Ready to work!"
Write-Host "========================================" -ForegroundColor Cyan