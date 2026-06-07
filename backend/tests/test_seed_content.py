import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"


def test_course_json_loads() -> None:
    course = json.loads((CONTENT / "course.json").read_text(encoding="utf-8"))
    assert len(course["parts"]) == 2
    part1 = course["parts"][0]
    assert part1["id"] == "part-1"
    assert len(part1["chapters"]) == 11


def test_all_exercise_files_exist() -> None:
    course = json.loads((CONTENT / "course.json").read_text(encoding="utf-8"))
    exercise_ids: list[str] = []
    for part in course["parts"]:
        for chapter in part["chapters"]:
            for exercise in chapter.get("exercises", []):
                exercise_ids.append(exercise["id"])

    assert len(exercise_ids) == 179
    for exercise_id in exercise_ids:
        path = CONTENT / "exercises" / f"{exercise_id}.json"
        assert path.exists(), f"Missing exercise file: {path}"
        data = json.loads(path.read_text(encoding="utf-8"))
        assert data["id"] == exercise_id
        assert "prompt_md" in data
        assert "grader" in data