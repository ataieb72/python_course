"""Generate grader modules and tests for Part II chapters 12-20."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACKEND = ROOT / "backend"
GRADERS = BACKEND / "graders"

IMPORT_BLOCK = '''import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from graders._util import basic_grade
'''

OVERRIDES: dict[str, dict] = {
    "12-1": {"required_all": ("pygame",), "required_any": ("set_mode", "display"), "min_lines": 0},
    "12-2": {"required_all": ("class ",), "required_any": ("pygame", "Surface"), "min_lines": 1},
    "12-3": {"required_all": ("class ", "blit"), "required_any": ("pygame", "Rect"), "min_lines": 1},
    "12-4": {"required_all": ("K_", "event"), "required_any": ("pygame", "key"), "min_lines": 1},
    "12-5": {"required_all": ("class ", "bullet"), "required_any": ("pygame", "K_"), "min_lines": 1},
    "15-1": {"required_all": ("plt",), "required_any": ("plot", "show", "matplotlib"), "min_lines": 0},
    "15-2": {"required_all": ("plt",), "required_any": ("color", "plot"), "min_lines": 0},
    "16-1": {"required_all": ("open(",), "required_any": ("csv", "reader", "json"), "min_lines": 1},
    "17-1": {"required_all": ("requests",), "required_any": ("get(", "json"), "min_lines": 1},
    "18-2": {"required_all": ("models",), "required_any": ("CharField", "TextField", "class "), "min_lines": 1},
}

CHAPTER_DEFAULTS: dict[int, dict] = {
    12: {"required_any": ("pygame", "import", "class ", "def "), "min_lines": 0},
    13: {"required_any": ("pygame", "import", "class ", "def ", "sprite"), "min_lines": 0},
    14: {"required_any": ("pygame", "import", "score", "class ", "def "), "min_lines": 0},
    15: {"required_any": ("matplotlib", "plt", "pyplot", "import", "plot"), "min_lines": 0},
    16: {"required_any": ("open(", "csv", "json", "import"), "min_lines": 0},
    17: {"required_any": ("requests", "import", "def ", "test_"), "min_lines": 0},
    18: {"required_any": ("django", "models", "def ", "class ", "#", "import"), "min_lines": 0},
    19: {"required_any": ("django", "login", "User", "def ", "#", "@"), "min_lines": 0},
    20: {"required_any": ("django", "template", "bootstrap", "#", "def "), "min_lines": 0},
}

SAMPLES: dict[str, tuple[str, str]] = {
    "12-1": (
        "import pygame\npygame.init()\nscreen = pygame.display.set_mode((800, 600))\n"
        "screen.fill((0, 0, 255))\npygame.display.flip()\nprint('blue sky ready')\n",
        "blue sky ready\n",
    ),
    "15-1": (
        "import matplotlib.pyplot as plt\ncubes = [n**3 for n in range(1, 6)]\n"
        "plt.plot(range(1, 6), cubes)\nplt.show()\nprint('plotted')\n",
        "plotted\n",
    ),
    "16-1": (
        "import json\nwith open('data.json', 'w') as f:\n    json.dump({'city': 'SF'}, f)\n"
        "with open('data.json') as f:\n    print(json.load(f))\n",
        "{'city': 'SF'}\n",
    ),
    "17-1": (
        "import requests\nresponse = requests.get('https://api.github.com')\n"
        "print(response.status_code)\n",
        "200\n",
    ),
    "18-1": (
        "# Created Django project with django-admin startproject .\nprint('django project ready')\n",
        "django project ready\n",
    ),
}


def spec_for(exercise_id: str, chapter_id: int) -> dict:
    if exercise_id in OVERRIDES:
        return OVERRIDES[exercise_id]
    return CHAPTER_DEFAULTS.get(chapter_id, {"required_any": ("#", "print", "import"), "min_lines": 0})


def render_grader(exercise_id: str, spec: dict) -> str:
    fail_msg = spec.get("fail_msg", "Your solution does not meet the exercise requirements yet.")
    lines = [
        f'"""Exercise {exercise_id} grader."""',
        IMPORT_BLOCK.strip(),
        "",
        "def grade(stdout: str, stderr: str, code: str) -> dict:",
        "    return basic_grade(",
        "        stdout, stderr, code,",
    ]
    if spec.get("required_all"):
        lines.append(f"        required_all={spec['required_all']!r},")
    if spec.get("required_any"):
        lines.append(f"        required_any={spec['required_any']!r},")
    lines.append(f"        min_lines={spec.get('min_lines', 0)},")
    lines.append(f"        fail_msg={fail_msg!r},")
    lines.append("    )")
    lines.append("")
    return "\n".join(lines)


def chapter_for(exercise_id: str) -> str:
    return f"ch{int(exercise_id.split('-')[0]):02d}"


def main() -> None:
    course = json.loads((ROOT / "content" / "course.json").read_text(encoding="utf-8"))
    exercise_ids: list[str] = []
    for chapter in course["parts"][1]["chapters"]:
        exercise_ids.extend(entry["id"] for entry in chapter["exercises"])

    if not exercise_ids:
        raise SystemExit("No Part II exercises in course.json — run sync_course_part2.py first")

    for exercise_id in exercise_ids:
        chapter_num = int(exercise_id.split("-")[0])
        spec = spec_for(exercise_id, chapter_num)
        chapter = chapter_for(exercise_id)
        out_dir = GRADERS / chapter
        out_dir.mkdir(parents=True, exist_ok=True)
        filename = f"ex_{exercise_id.replace('-', '_')}.py"
        (out_dir / filename).write_text(render_grader(exercise_id, spec), encoding="utf-8")
        print(f"wrote {chapter}/{filename}")

    test_lines = [
        "import importlib.util",
        "import sys",
        "from pathlib import Path",
        "",
        "BACKEND_ROOT = Path(__file__).resolve().parents[2]",
        "sys.path.insert(0, str(BACKEND_ROOT))",
        "",
        "SAMPLES = [",
    ]
    for exercise_id in exercise_ids:
        if exercise_id not in SAMPLES:
            continue
        chapter = chapter_for(exercise_id)
        name = f"ex_{exercise_id.replace('-', '_')}"
        code, stdout = SAMPLES[exercise_id]
        test_lines.append(f"    (\"{chapter}/{name}.py\", {code!r}, {stdout!r}),")
    test_lines.extend(
        [
            "]",
            "",
            "",
            "def _load(path: str):",
            "    full = BACKEND_ROOT / \"graders\" / path",
            "    spec = importlib.util.spec_from_file_location(full.stem, full)",
            "    module = importlib.util.module_from_spec(spec)",
            "    spec.loader.exec_module(module)",
            "    return module",
            "",
            "",
            "def test_ch12_through_ch20_graders_pass_samples() -> None:",
            "    for path, code, stdout in SAMPLES:",
            "        grader = _load(path)",
            "        result = grader.grade(stdout, \"\", code)",
            "        assert result[\"passed\"] is True, f\"{path} should pass: {result}\"",
            "",
            "",
            "def test_ch12_through_ch20_graders_exist_for_all_part_ii() -> None:",
            "    import json",
            "",
            "    content_root = BACKEND_ROOT.parent / \"content\"",
            "    course = json.loads((content_root / \"course.json\").read_text(encoding=\"utf-8\"))",
            "    missing = []",
            "    for chapter in course[\"parts\"][1][\"chapters\"]:",
            "        for entry in chapter.get(\"exercises\", []):",
            "            exercise = json.loads(",
            "                (content_root / \"exercises\" / f\"{entry['id']}.json\").read_text(encoding=\"utf-8\")",
            "            )",
            "            grader_path = exercise[\"grader\"][\"path\"]",
            "            if not (BACKEND_ROOT / grader_path).exists():",
            "                missing.append(entry[\"id\"])",
            "    assert not missing, f\"Missing Part II graders: {missing}\"",
            "",
            "",
            "def test_ch12_through_ch20_graders_fail_empty_code() -> None:",
            "    for path, _, _ in SAMPLES:",
            "        grader = _load(path)",
            "        result = grader.grade(\"\", \"\", \"\")",
            "        assert result[\"passed\"] is False, f\"{path} should fail empty code\"",
            "",
        ]
    )
    test_path = BACKEND / "tests" / "graders" / "test_ch12_through_ch20_graders.py"
    test_path.write_text("\n".join(test_lines) + "\n", encoding="utf-8")
    print(f"wrote {test_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()