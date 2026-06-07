import importlib.util
import sys
from pathlib import Path

BACKEND_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BACKEND_ROOT))

SAMPLES = [
    ("ch12/ex_12_1.py", "import pygame\npygame.init()\nscreen = pygame.display.set_mode((800, 600))\nscreen.fill((0, 0, 255))\npygame.display.flip()\nprint('blue sky ready')\n", 'blue sky ready\n'),
    ("ch15/ex_15_1.py", "import matplotlib.pyplot as plt\ncubes = [n**3 for n in range(1, 6)]\nplt.plot(range(1, 6), cubes)\nplt.show()\nprint('plotted')\n", 'plotted\n'),
    ("ch16/ex_16_1.py", "import json\nwith open('data.json', 'w') as f:\n    json.dump({'city': 'SF'}, f)\nwith open('data.json') as f:\n    print(json.load(f))\n", "{'city': 'SF'}\n"),
    ("ch17/ex_17_1.py", "import requests\nresponse = requests.get('https://api.github.com')\nprint(response.status_code)\n", '200\n'),
    ("ch18/ex_18_1.py", "# Created Django project with django-admin startproject .\nprint('django project ready')\n", 'django project ready\n'),
]


def _load(path: str):
    full = BACKEND_ROOT / "graders" / path
    spec = importlib.util.spec_from_file_location(full.stem, full)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_ch12_through_ch20_graders_pass_samples() -> None:
    for path, code, stdout in SAMPLES:
        grader = _load(path)
        result = grader.grade(stdout, "", code)
        assert result["passed"] is True, f"{path} should pass: {result}"


def test_ch12_through_ch20_graders_exist_for_all_part_ii() -> None:
    import json

    content_root = BACKEND_ROOT.parent / "content"
    course = json.loads((content_root / "course.json").read_text(encoding="utf-8"))
    missing = []
    for chapter in course["parts"][1]["chapters"]:
        for entry in chapter.get("exercises", []):
            exercise = json.loads(
                (content_root / "exercises" / f"{entry['id']}.json").read_text(encoding="utf-8")
            )
            grader_path = exercise["grader"]["path"]
            if not (BACKEND_ROOT / grader_path).exists():
                missing.append(entry["id"])
    assert not missing, f"Missing Part II graders: {missing}"


def test_ch12_through_ch20_graders_fail_empty_code() -> None:
    for path, _, _ in SAMPLES:
        grader = _load(path)
        result = grader.grade("", "", "")
        assert result["passed"] is False, f"{path} should fail empty code"

