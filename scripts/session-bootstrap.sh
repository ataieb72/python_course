#!/usr/bin/env bash
set -e

echo "========================================"
echo " Python Course Session Bootstrap"
echo "========================================"

echo "## Recent Commits"
if command -v git &>/dev/null && [ -d .git ]; then
    git --no-pager log --oneline -10 2>/dev/null || echo "  (no commits yet)"
else
    echo "  (not a git repository)"
fi

echo -e "\n## Uncommitted Changes"
if command -v git &>/dev/null && [ -d .git ]; then
    git --no-pager status --short 2>/dev/null || echo "  (none)"
else
    echo "  (n/a)"
fi

echo -e "\n## Task Status"
EPIC_DIR="docs/backlog/epics"
if [ -d "$EPIC_DIR" ]; then
    found=0
    for f in "$EPIC_DIR"/*.md; do
        [ -f "$f" ] || continue
        found=1
        name=$(basename "$f" .md)
        ready=$(grep -o '⬚' "$f" 2>/dev/null | wc -l | tr -d ' ')
        blocked=$(grep -o '🚫' "$f" 2>/dev/null | wc -l | tr -d ' ')
        progress=$(grep -o '🔄' "$f" 2>/dev/null | wc -l | tr -d ' ')
        done_count=$(grep -o '✅' "$f" 2>/dev/null | wc -l | tr -d ' ')
        total=$((ready + blocked + progress + done_count))
        echo "  $name  ⬚:$ready  🚫:$blocked  🔄:$progress  ✅:$done_count  ($total tasks)"
    done
    [ "$found" -eq 0 ] && echo "  (no epics yet — run /product-writer then /spec-agent)"
fi

echo -e "\n## Test Check"
if command -v pytest &>/dev/null; then
    if pytest -q; then
        echo "  ✅ pytest passed"
    else
        echo "  ❌ pytest failed"
    fi
else
    echo "  (pytest not installed — run: pip install -r requirements.txt)"
fi

echo -e "\n========================================"
echo " Bootstrap complete. Ready to work!"
echo "========================================"