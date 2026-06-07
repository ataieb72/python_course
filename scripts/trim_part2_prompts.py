"""Trim bloated Part II exercise prompts from PDF bleed-through."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXERCISES = ROOT / "content" / "exercises"

BLEED_MARKERS = [
    r"\nGetting Started with Django\b",
    r"\nstarting an app\b",
    r"\nGenerating Data\b",
    r"\nDownloading Data\b",
    r"\nWorking with APIs\b",
    r"\nStyling and Deploying\b",
    r"\nAlien Invasion\b",
    r"\n\(continued\)",
]


def trim_prompt(prompt_md: str, max_len: int = 2000) -> str:
    text = prompt_md
    for marker in BLEED_MARKERS:
        match = re.search(marker, text, re.IGNORECASE)
        if match:
            text = text[: match.start()].rstrip()
    if len(text) > max_len:
        text = text[:max_len].rsplit("\n", 1)[0].rstrip()
    return text + "\n"


def main() -> None:
    for path in sorted(EXERCISES.glob("*.json")):
        chapter_id = int(path.stem.split("-")[0])
        if chapter_id < 12:
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        original = data["prompt_md"]
        trimmed = trim_prompt(original)
        if trimmed != original:
            data["prompt_md"] = trimmed
            path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
            print(f"trimmed {data['id']}")


if __name__ == "__main__":
    main()