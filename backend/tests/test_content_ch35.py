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


def test_ch03_through_ch05_exercise_files_exist() -> None:
    expected_counts = {3: 11, 4: 15, 5: 13}
    total = 0
    for chapter_id, count in expected_counts.items():
        entries = _chapter_exercises(chapter_id)
        assert len(entries) == count, f"chapter {chapter_id} expected {count} exercises"
        total += count
        for entry in entries:
            exercise_id = entry["id"]
            path = EXERCISES / f"{exercise_id}.json"
            assert path.exists(), f"missing exercise file {exercise_id}"
            data = json.loads(path.read_text(encoding="utf-8"))
            assert data["chapter_id"] == chapter_id
            assert data["prompt_md"].startswith(f"## Exercise {exercise_id}:")
            assert len(data["prompt_md"]) > 80
            assert data["grader"]["path"].startswith(f"graders/ch{chapter_id:02d}/")
    assert total >= 30


def test_ch03_through_ch05_chapter_reader_sections() -> None:
    for chapter_id in (3, 4, 5):
        chapter = json.loads((CHAPTERS / f"ch{chapter_id:02d}.json").read_text(encoding="utf-8"))
        assert chapter["sections"], f"chapter {chapter_id} has no sections"
        assert any(section["body_md"].strip() for section in chapter["sections"])
        assert not chapter["sections"][0]["id"] == "overview" or len(chapter["sections"]) > 1