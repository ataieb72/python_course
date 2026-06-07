import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
EXERCISES = CONTENT / "exercises"


def test_ch01_all_exercises_have_prompt_md() -> None:
    for exercise_id in ("1-1", "1-2", "1-3"):
        data = json.loads((EXERCISES / f"{exercise_id}.json").read_text(encoding="utf-8"))
        assert data["prompt_md"].startswith(f"## Exercise {exercise_id}:")
        assert "TODO: Extract full prompt" not in data["prompt_md"]
        assert len(data["prompt_md"]) > 80


def test_course_json_lists_twenty_chapters() -> None:
    course = json.loads((CONTENT / "course.json").read_text(encoding="utf-8"))
    chapter_ids = [
        chapter["id"]
        for part in course["parts"]
        for chapter in part["chapters"]
    ]
    assert chapter_ids == list(range(1, 21))


def test_ch02_exercise_count_is_11() -> None:
    course = json.loads((CONTENT / "course.json").read_text(encoding="utf-8"))
    chapter2 = next(
        chapter
        for part in course["parts"]
        for chapter in part["chapters"]
        if chapter["id"] == 2
    )
    assert len(chapter2["exercises"]) == 11

    for number in range(1, 12):
        exercise_id = f"2-{number}"
        data = json.loads((EXERCISES / f"{exercise_id}.json").read_text(encoding="utf-8"))
        assert "TODO: Extract full prompt" not in data["prompt_md"]