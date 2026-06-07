import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
EXERCISES = CONTENT / "exercises"
CHAPTERS = CONTENT / "chapters"


def _part2_chapters() -> list[dict]:
    course = json.loads((CONTENT / "course.json").read_text(encoding="utf-8"))
    return course["parts"][1]["chapters"]


def test_part2_not_coming_soon() -> None:
    course = json.loads((CONTENT / "course.json").read_text(encoding="utf-8"))
    part2 = course["parts"][1]
    assert part2.get("coming_soon") is False


def test_part2_exercise_counts() -> None:
    expected = {12: 5, 13: 6, 14: 6, 15: 10, 16: 8, 17: 3, 18: 8, 19: 5, 20: 5}
    for chapter in _part2_chapters():
        assert len(chapter["exercises"]) == expected[chapter["id"]]


def test_part2_exercise_files_exist() -> None:
    for chapter in _part2_chapters():
        for entry in chapter["exercises"]:
            path = EXERCISES / f"{entry['id']}.json"
            assert path.exists(), f"missing {entry['id']}"
            data = json.loads(path.read_text(encoding="utf-8"))
            assert data["chapter_id"] == chapter["id"]
            assert len(data["prompt_md"]) < 3000, f"{entry['id']} prompt looks bloated"


def test_part2_chapter_reader_files_exist() -> None:
    for chapter_id in range(12, 21):
        path = CHAPTERS / f"ch{chapter_id}.json"
        assert path.exists(), f"missing chapter file ch{chapter_id}"
        chapter = json.loads(path.read_text(encoding="utf-8"))
        assert chapter["sections"], f"ch{chapter_id} has no sections"