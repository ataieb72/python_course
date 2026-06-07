import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
EXERCISES = CONTENT / "exercises"
CHAPTERS = CONTENT / "chapters"


def _chapter_exercises(chapter_id: int) -> list[dict]:
    course = json.loads((CONTENT / "course.json").read_text(encoding="utf-8"))
    return next(
        chapter["exercises"]
        for part in course["parts"]
        for chapter in part["chapters"]
        if chapter["id"] == chapter_id
    )


def test_ch09_through_ch11_exercise_files_exist() -> None:
    expected_counts = {9: 15, 10: 13, 11: 3}
    for chapter_id, count in expected_counts.items():
        entries = _chapter_exercises(chapter_id)
        assert len(entries) == count, f"chapter {chapter_id} expected {count} exercises"
        for entry in entries:
            exercise_id = entry["id"]
            path = EXERCISES / f"{exercise_id}.json"
            assert path.exists(), f"missing exercise file {exercise_id}"
            data = json.loads(path.read_text(encoding="utf-8"))
            assert data["chapter_id"] == chapter_id
            assert data["prompt_md"].startswith(f"## Exercise {exercise_id}:")
            assert len(data["prompt_md"]) > 60
            assert len(data["prompt_md"]) < 3000, f"{exercise_id} prompt looks bloated"
            assert data["grader"]["path"].startswith(f"graders/ch{chapter_id:02d}/")


def test_ch11_exercises_exist() -> None:
    entries = _chapter_exercises(11)
    exercise_ids = [entry["id"] for entry in entries]
    assert exercise_ids == ["11-1", "11-2", "11-3"]
    for exercise_id in exercise_ids:
        assert (EXERCISES / f"{exercise_id}.json").exists()


def test_ch11_exercises_have_unittest_grader_style() -> None:
    for exercise_id in ("11-1", "11-2", "11-3"):
        data = json.loads((EXERCISES / f"{exercise_id}.json").read_text(encoding="utf-8"))
        assert data["grader"].get("style") == "unittest", f"{exercise_id} should use unittest grader"
        prompt = data["prompt_md"].lower()
        assert "unittest" in prompt or "test_" in prompt, f"{exercise_id} prompt should mention testing"


def test_ch09_through_ch11_chapter_reader_sections() -> None:
    for chapter_id in (9, 10, 11):
        chapter = json.loads((CHAPTERS / f"ch{chapter_id:02d}.json").read_text(encoding="utf-8"))
        assert chapter["sections"], f"chapter {chapter_id} has no sections"
        assert any(section["body_md"].strip() for section in chapter["sections"])
        assert not chapter["sections"][0]["id"] == "overview" or len(chapter["sections"]) > 1