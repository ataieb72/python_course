"""Add level-1 hints to Chapter 1–2 exercise JSON files."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HINTS: dict[str, str] = {
    "1-1": "Visit https://python.org and note one topic that interests you.",
    "1-2": "Check spelling in your print() call and string.",
    "1-3": "Use print() to describe a game, website, or app you would like to build.",
    "2-1": 'Try: message = "Hello"\nprint(message)',
    "2-2": "Use two print() calls with different strings.",
    "2-3": 'name = "Ada"\nprint(f"Hello, {name}!")',
    "2-4": "Use name.lower(), name.upper(), and name.title().",
    "2-5": "Include quotation marks around the quote in your output.",
    "2-6": r"Use \n or \t inside your string to add line breaks or tabs.",
    "2-7": 'name = "  ada  "\nprint(name.strip())',
    "2-8": "print(8 + 8)",
    "2-9": 'number = 7\nprint(f"My favorite number is {number}.")',
    "2-10": '# This program greets the user\nprint("Hello!")',
    "2-11": "Type: import this",
}

for exercise_id, hint in HINTS.items():
    path = ROOT / "content" / "exercises" / f"{exercise_id}.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["hints"] = [hint]
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"updated {exercise_id}")