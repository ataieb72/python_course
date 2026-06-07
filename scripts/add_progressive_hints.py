"""Expand exercise hints to 3 progressive levels for all exercises."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXERCISES = ROOT / "content" / "exercises"

LEVEL2_BY_CHAPTER: dict[int, str] = {
    1: "Re-read the prompt and identify the one action the book asks for.",
    2: "Start with a variable assignment, then use print() or a string method.",
    3: "Build a small list first, then loop or index into it.",
    4: "Use range() or slicing — print one item at a time to verify.",
    5: "Write one if/elif chain for a single case before expanding.",
    6: "Create the dictionary, then loop with .items() to print pairs.",
    7: "Wrap input() in a loop or condition; test with the sample inputs.",
    8: "Define the function, call it once, and check the return value.",
    9: "Define the class with __init__, then create an instance and call its methods.",
    10: "Use with open(...) as f — read or write one line at a time first.",
    11: "Import unittest, write one test method, then run unittest.main().",
    12: "Import pygame, create a display surface, and run a basic game loop.",
    13: "Reuse your game loop pattern — add sprites as Rect-based classes.",
    14: "Find the scoring logic in the game loop and update a score variable.",
    15: "Import matplotlib.pyplot as plt; plot a small dataset before scaling up.",
    16: "Open the file with csv or json, read one record, then process the full file.",
    17: "Use requests.get() and inspect response.status_code before parsing JSON.",
    18: "Work in your Django project: models.py, views.py, or urls.py as prompted.",
    19: "Extend the Django user flow — check login, logout, or @login_required.",
    20: "Adjust templates or static files; verify the page in your local runserver.",
}

LEVEL3_BY_CHAPTER: dict[int, str] = {
    1: "Record your answer in a comment or short print() — any runnable code passes.",
    2: "Match the exact string the exercise expects, including capitalization.",
    3: "Use descriptive list names and print each element on its own line.",
    4: "For large ranges, confirm the first and last values look correct.",
    5: "Test both True and False branches with different variable values.",
    6: "Use f-strings when printing dictionary items for readable output.",
    7: "For while loops with input, include a quit/break condition.",
    8: "Use default parameter values where the exercise suggests them.",
    9: "For inheritance exercises, call super().__init__() in the child class.",
    10: "Use try/except FileNotFoundError when reading files that may be missing.",
    11: "Use setUp() for shared test fixtures when the exercise asks for it.",
    12: "Set screen dimensions in settings or constants; call pygame.display.flip() each frame.",
    13: "Group related sprites in a pygame.sprite.Group for batch updates.",
    14: "Store high score in settings and reset score when starting a new game.",
    15: "Label axes and set an appropriate figure size for readability.",
    16: "Print a summary line after processing — count rows or show a sample.",
    17: "Handle API errors gracefully with if response.status_code == 200.",
    18: "Run manage.py migrate after model changes; test in the Django shell.",
    19: "Redirect unauthorized users to login; flash a message on success.",
    20: "Use {% extends %} and {% block %} to keep templates DRY.",
}

FALLBACK_LEVEL1 = "Re-read the exercise prompt and try one small step."


def level1_hint(data: dict) -> str:
    existing = data.get("hints") or []
    if existing:
        return existing[0]
    chapter_id = data["chapter_id"]
    title = data["title"]
    if chapter_id >= 18:
        return f"Follow the Django steps for '{title}' in your local project."
    if chapter_id >= 12:
        return f"Implement the '{title}' feature in your project files."
    return FALLBACK_LEVEL1


def build_hints(data: dict) -> list[str]:
    chapter_id = data["chapter_id"]
    level1 = level1_hint(data)
    level2 = LEVEL2_BY_CHAPTER.get(chapter_id, "Break the problem into smaller steps.")
    level3 = LEVEL3_BY_CHAPTER.get(chapter_id, level1)
    return [level1, level2, level3]


def main() -> None:
    count = 0
    for path in sorted(EXERCISES.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        data["hints"] = build_hints(data)
        path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        count += 1
    print(f"Updated {count} exercises with 3 progressive hints each")


if __name__ == "__main__":
    main()