"""Sync Part II exercise entries in course.json from extracted exercise files."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
EXERCISES = CONTENT / "exercises"


def part2_exercise_ids() -> dict[int, list[dict]]:
    by_chapter: dict[int, list[dict]] = {ch: [] for ch in range(12, 21)}
    for path in sorted(EXERCISES.glob("*.json")):
        match = re.match(r"^(\d+)-(\d+)$", path.stem)
        if not match:
            continue
        chapter_id = int(match.group(1))
        if chapter_id < 12:
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        by_chapter[chapter_id].append(
            {
                "id": data["id"],
                "title": data["title"],
                "order": int(match.group(2)),
            }
        )
    for chapter_id in by_chapter:
        by_chapter[chapter_id].sort(key=lambda item: item["order"])
    return by_chapter


def main() -> None:
    course_path = CONTENT / "course.json"
    course = json.loads(course_path.read_text(encoding="utf-8"))
    by_chapter = part2_exercise_ids()
    part2 = course["parts"][1]
    part2["coming_soon"] = False

    for chapter in part2["chapters"]:
        chapter["exercises"] = by_chapter.get(chapter["id"], [])

    course_path.write_text(json.dumps(course, indent=2) + "\n", encoding="utf-8")
    total = sum(len(ch["exercises"]) for ch in part2["chapters"])
    print(f"Synced Part II: {total} exercises, coming_soon=False")


if __name__ == "__main__":
    main()