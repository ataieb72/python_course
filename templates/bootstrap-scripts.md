# Bootstrap Script Template

> The **Onboard** skill generates platform-specific bootstrap scripts from this template.

## PowerShell (`scripts/session-bootstrap.ps1`)

```powershell
#!/usr/bin/env pwsh
param([switch]$SkipBuild)

Write-Host "========================================" -ForegroundColor Cyan
Write-Host " {{PROJECT_NAME}} Session Bootstrap"
Write-Host "========================================" -ForegroundColor Cyan

# Recent commits
Write-Host "## Recent Commits" -ForegroundColor Yellow
git --no-pager log --oneline -10

# Uncommitted changes
Write-Host "`n## Uncommitted Changes" -ForegroundColor Yellow
git --no-pager status --short

# Task status from epic files
Write-Host "## Task Status (from epic files)" -ForegroundColor Yellow
$epicDir = "docs/backlog/epics"
if (Test-Path $epicDir) {
    Get-ChildItem "$epicDir/*.md" | ForEach-Object {
        $content = Get-Content $_.FullName -Raw
        $ready = ([regex]::Matches($content, '⬚')).Count
        $blocked = ([regex]::Matches($content, '🚫')).Count
        $progress = ([regex]::Matches($content, '🔄')).Count
        $done = ([regex]::Matches($content, '✅')).Count
        $total = $ready + $blocked + $progress + $done
        $name = $_.BaseName
        Write-Host "  $name  ⬚:$ready  🚫:$blocked  🔄:$progress  ✅:$done  ($total tasks)"
    }
}

# Build check (unless skipped)
if (-not $SkipBuild) {
    Write-Host "`n## Build Check" -ForegroundColor Yellow
    # {{BUILD_COMMANDS}}
}

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host " Bootstrap complete. Ready to work!"
Write-Host "========================================" -ForegroundColor Cyan
```

## Bash (`scripts/session-bootstrap.sh`)

```bash
#!/usr/bin/env bash
set -e

echo "========================================"
echo " {{PROJECT_NAME}} Session Bootstrap"
echo "========================================"

echo "## Recent Commits"
git --no-pager log --oneline -10

echo -e "\n## Uncommitted Changes"
git --no-pager status --short

echo -e "\n## Task Status"
EPIC_DIR="docs/backlog/epics"
if [ -d "$EPIC_DIR" ]; then
    for f in "$EPIC_DIR"/*.md; do
        [ -f "$f" ] || continue
        name=$(basename "$f" .md)
        ready=$(grep -c '⬚' "$f" 2>/dev/null || echo 0)
        blocked=$(grep -c '🚫' "$f" 2>/dev/null || echo 0)
        progress=$(grep -c '🔄' "$f" 2>/dev/null || echo 0)
        done_count=$(grep -c '✅' "$f" 2>/dev/null || echo 0)
        total=$((ready + blocked + progress + done_count))
        echo "  $name  ⬚:$ready  🚫:$blocked  🔄:$progress  ✅:$done_count  ($total tasks)"
    done
fi

echo -e "\n========================================"
echo " Bootstrap complete. Ready to work!"
echo "========================================"
```
