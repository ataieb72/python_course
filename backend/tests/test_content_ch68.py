import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import extract_pdf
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


def test_ch06_through_ch08_exercise_files_exist() -> None:
    for chapter_id in (6, 7, 8):
        entries = _chapter_exercises(chapter_id)
        assert len(entries) >= 5, f"chapter {chapter_id} should have multiple exercises"
        for entry in entries:
            exercise_id = entry["id"]
            path = EXERCISES / f"{exercise_id}.json"
            assert path.exists(), f"missing exercise file {exercise_id}"
            data = json.loads(path.read_text(encoding="utf-8"))
            assert data["chapter_id"] == chapter_id
            assert data["prompt_md"].startswith(f"## Exercise {exercise_id}:")
            assert len(data["prompt_md"]) > 60
            assert data["grader"]["path"].startswith(f"graders/ch{chapter_id:02d}/")


def test_ch06_through_ch08_chapter_reader_sections() -> None:
    for chapter_id in (6, 7, 8):
        chapter = json.loads((CHAPTERS / f"ch{chapter_id:02d}.json").read_text(encoding="utf-8"))
        assert chapter["sections"], f"chapter {chapter_id} has no sections"
        assert any(section["body_md"].strip() for section in chapter["sections"])


def test_input_exercises_have_stdin_lines() -> None:
    for exercise_id, stdin_lines in extract_pdf.INPUT_EXERCISES.items():
        data = json.loads((EXERCISES / f"{exercise_id}.json").read_text(encoding="utf-8"))
        assert data["requires_input"] is True, f"{exercise_id} should require input"
        assert data["stdin_lines"] == stdin_lines, f"{exercise_id} stdin_lines mismatch"

    for chapter_id in (6, 7, 8):
        for entry in _chapter_exercises(chapter_id):
            exercise_id = entry["id"]
            data = json.loads((EXERCISES / f"{exercise_id}.json").read_text(encoding="utf-8"))
            if data["requires_input"]:
                assert data["stdin_lines"], f"{exercise_id} marked requires_input without stdin_lines"