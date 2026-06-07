import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EXERCISES = ROOT / "content" / "exercises"


def test_all_exercises_have_three_progressive_hints() -> None:
    for path in sorted(EXERCISES.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        hints = data.get("hints", [])
        assert len(hints) == 3, f"{data['id']} should have 3 hints, got {len(hints)}"
        assert all(isinstance(h, str) and h.strip() for h in hints), f"{data['id']} has empty hint"