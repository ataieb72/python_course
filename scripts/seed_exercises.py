"""Generate exercise JSON stubs from content/course.json."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
course = json.loads((ROOT / "content/course.json").read_text(encoding="utf-8"))
ex_dir = ROOT / "content/exercises"
ex_dir.mkdir(parents=True, exist_ok=True)

for part in course["parts"]:
    for chapter in part["chapters"]:
        for exercise in chapter.get("exercises", []):
            exercise_id = exercise["id"]
            chapter_id = chapter["id"]
            chapter_dir = f"ch{chapter_id:02d}"
            data = {
                "id": exercise_id,
                "chapter_id": chapter_id,
                "chapter_title": chapter["title"],
                "title": exercise["title"],
                "prompt_md": (
                    f"## Exercise {exercise_id}: {exercise['title']}\n\n"
                    f"<!-- TODO: Extract full prompt from PDF -->\n\n"
                    f"Complete this exercise from *Python Crash Course* Chapter {chapter_id}."
                ),
                "starter_code": "# Write your code here\n",
                "grader": {
                    "type": "module",
                    "path": f"graders/{chapter_dir}/ex_{exercise_id.replace('-', '_')}.py",
                },
                "hints": [],
                "requires_input": False,
                "stdin_lines": [],
            }
            (ex_dir / f"{exercise_id}.json").write_text(
                json.dumps(data, indent=2) + "\n",
                encoding="utf-8",
            )
            print(f"wrote {exercise_id}")