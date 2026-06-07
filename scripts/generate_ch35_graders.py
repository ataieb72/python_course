"""Generate grader modules and sample solutions for chapters 3-5."""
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

SPECS: dict[str, dict] = {
    # Chapter 3
    "3-1": {"required_all": ("[", "print"), "min_lines": 2, "hint": "names = ['Ada', 'Bob']; print(names[0])"},
    "3-2": {"required_all": ("for", "print"), "min_lines": 2, "hint": "Use a for loop to print a greeting for each name."},
    "3-3": {"required_all": ("[", "print"), "min_lines": 3, "hint": "Create a list of items and print each one."},
    "3-4": {"required_all": ("[", "print"), "min_lines": 3, "hint": "Store guests in a list and print an invitation for each."},
    "3-5": {"required_any": ("append(", "insert(", "remove(", "del "), "required_all": ("print",), "min_lines": 3},
    "3-6": {"required_all": ("insert(", "append(", "print"), "min_lines": 4},
    "3-7": {"required_all": ("pop(", "del ", "print"), "min_lines": 3},
    "3-8": {"required_any": (".sort(", "sorted(", ".reverse(", ".pop(", ".insert("), "required_all": ("print",), "min_lines": 3},
    "3-9": {"required_all": ("len(", "print"), "min_lines": 1},
    "3-10": {"required_any": (".sort(", "sorted(", ".reverse(", "len("), "required_all": ("print",), "min_lines": 1},
    "3-11": {"required_all": ("[", "print"), "min_lines": 1, "fail_msg": "Use a list in your program and print something."},
    # Chapter 4
    "4-1": {"required_all": ("for", "print"), "min_lines": 4},
    "4-2": {"required_all": ("for", "print"), "min_lines": 3},
    "4-3": {"required_all": ("for", "print"), "min_lines": 10},
    "4-4": {"required_all": ("for", "print"), "min_lines": 1},
    "4-5": {"required_any": ("sum(", "min(", "max(", "for"), "min_lines": 1},
    "4-6": {"required_all": ("for", "print"), "min_lines": 5},
    "4-7": {"required_all": ("for", "print"), "min_lines": 5},
    "4-8": {"required_all": ("for", "print"), "min_lines": 5},
    "4-9": {"required_all": ("print",), "required_any": ("for", "[", "[:]"), "min_lines": 1},
    "4-10": {"required_all": ("print",), "required_any": ("[", "[:]"), "min_lines": 2},
    "4-11": {"required_all": ("for", "print"), "min_lines": 4},
    "4-12": {"required_all": ("for", "print"), "min_lines": 4},
    "4-13": {"required_all": ("for", "print"), "min_lines": 3},
    "4-14": {"required_all": ("#",), "min_lines": 0, "fail_msg": "Add at least one comment about PEP 8 style."},
    "4-15": {"required_all": ("#",), "min_lines": 0, "fail_msg": "Add comments reviewing your code."},
    # Chapter 5
    "5-1": {"required_all": ("print",), "required_any": ("==", "!=", " in ", " not in ", ">", "<"), "min_lines": 10},
    "5-2": {"required_all": ("print",), "required_any": ("==", "!=", " in ", " not in ", ">", "<"), "min_lines": 10},
    "5-3": {"required_all": ("if", "print"), "min_lines": 1},
    "5-4": {"required_all": ("if", "else", "print"), "min_lines": 1},
    "5-5": {"required_all": ("if", "elif", "print"), "min_lines": 1},
    "5-6": {"required_all": ("if", "elif", "print"), "min_lines": 1},
    "5-7": {"required_all": ("if", "print"), "required_any": ("in ", "not in"), "min_lines": 3},
    "5-8": {"required_all": ("if", "for", "print"), "min_lines": 2},
    "5-9": {"required_all": ("if", "print"), "min_lines": 1},
    "5-10": {"required_all": ("if", "print"), "min_lines": 1},
    "5-11": {"required_all": ("if", "print"), "min_lines": 5},
    "5-12": {"required_all": ("if", "print"), "min_lines": 1},
    "5-13": {"required_any": ("print", "#"), "min_lines": 0, "fail_msg": "Record your ideas with print() or comments."},
}

SAMPLES: dict[str, tuple[str, str]] = {
    "3-1": ("names = ['Ada', 'Bob', 'Chen']\nprint(names[0])\nprint(names[1])\nprint(names[2])\n", "Ada\nBob\nChen\n"),
    "3-2": ("names = ['Ada', 'Bob']\nfor name in names:\n    print(f'Hello, {name}!')\n", "Hello, Ada!\nHello, Bob!\n"),
    "3-3": ("items = ['car', 'bike', 'boat']\nfor item in items:\n    print(item)\n", "car\nbike\nboat\n"),
    "3-4": ("guests = ['Ada', 'Bob', 'Chen']\nfor g in guests:\n    print(f'Please come, {g}!')\n", "Please come, Ada!\nPlease come, Bob!\nPlease come, Chen!\n"),
    "3-5": ("guests = ['Ada', 'Bob']\nguests[0] = 'Zoe'\nguests.append('Chen')\nfor g in guests:\n    print(g)\n", "Zoe\nBob\nChen\n"),
    "3-6": ("guests = ['Ada', 'Bob']\nprint('Bigger table!')\nguests.insert(0, 'Zoe')\nguests.insert(2, 'Li')\nguests.append('Chen')\nfor g in guests:\n    print(g)\n", "Bigger table!\nZoe\nAda\nLi\nBob\nChen\n"),
    "3-7": ("guests = ['Ada', 'Bob', 'Chen', 'Dee']\nprint('Only two seats')\nwhile len(guests) > 2:\n    removed = guests.pop()\n    print(f'Sorry {removed}')\nfor g in guests:\n    print(f'Welcome {g}')\ndel guests[0]\ndel guests[0]\nprint(guests)\n", "Only two seats\nSorry Dee\nSorry Chen\nWelcome Ada\nWelcome Bob\n[]\n"),
    "3-8": ("places = ['Paris', 'Tokyo', 'Cairo', 'NYC', 'Rome']\nprint(places)\nprint(sorted(places))\nprint(places)\nplaces.reverse()\nprint(places)\nplaces.reverse()\nprint(places)\nplaces.sort()\nprint(places)\nplaces.sort(reverse=True)\nprint(places)\n", "Paris\nTokyo\nCairo\nNYC\nRome\n"),
    "3-9": ("guests = ['Ada', 'Bob', 'Chen']\nprint(f'Inviting {len(guests)} people.')\n", "Inviting 3 people.\n"),
    "3-10": ("cars = ['bmw', 'audi', 'toyota']\nprint(len(cars))\nprint(sorted(cars))\ncars.reverse()\nprint(cars)\n", "3\n"),
    "3-11": ("names = ['Ada']\nprint(names[0])\n", "Ada\n"),
    "4-1": ("pizzas = ['pepperoni', 'cheese', 'veggie']\nfor p in pizzas:\n    print(f'I like {p} pizza.')\nprint('I really love pizza!')\n", "I like pepperoni pizza.\nI like cheese pizza.\nI like veggie pizza.\nI really love pizza!\n"),
    "4-2": ("animals = ['dog', 'cat', 'bird']\nfor a in animals:\n    print(a.title())\n", "Dog\nCat\nBird\n"),
    "4-3": ("for n in range(1, 21):\n    print(n)\n", "\n".join(str(i) for i in range(1, 21)) + "\n"),
    "4-4": ("for n in range(1, 1_000_001):\n    print(n)\n    break\n", "1\n"),
    "4-5": ("print(min(range(1, 1_000_001)))\n", "1\n"),
    "4-6": ("for n in range(1, 20, 2):\n    print(n)\n", "1\n3\n5\n7\n9\n11\n13\n15\n17\n19\n"),
    "4-7": ("for n in range(3, 31, 3):\n    print(n)\n", "3\n6\n9\n12\n15\n18\n21\n24\n27\n30\n"),
    "4-8": ("cubes = [n**3 for n in range(1, 11)]\nfor c in cubes:\n    print(c)\n", "1\n8\n27\n64\n125\n216\n343\n512\n729\n1000\n"),
    "4-9": ("cubes = [n**3 for n in range(1, 11)]\nprint(cubes[:3])\n", "[1, 8, 27]\n"),
    "4-10": ("items = list(range(3))\nprint(items[:2])\nprint(items[1:])\n", "[0, 1]\n[1, 2]\n"),
    "4-11": ("mine = ['a', 'b']\nfriend = mine[:]\nmine.append('c')\nfor p in mine:\n    print(p)\nfor p in friend:\n    print(p)\n", "a\nb\nc\na\nb\n"),
    "4-12": ("foods = ['pizza', 'salad']\nfor f in foods:\n    print(f)\nprint('done')\nfor f in foods:\n    print(f.upper())\n", "pizza\nsalad\ndone\nPIZZA\nSALAD\n"),
    "4-13": ("buffet = ('rice', 'beans', 'tofu')\nfor item in buffet:\n    print(item)\n", "rice\nbeans\ntofu\n"),
    "4-14": ("# PEP 8 recommends readable spacing.\nprint('styled')\n", "styled\n"),
    "4-15": ("# Review: clear names and comments help readability.\nprint('ok')\n", "ok\n"),
    "5-1": ("car = 'subaru'\nprint(car == 'subaru')\nprint(car == 'audi')\nprint(car != 'audi')\nprint(car == 'subaru' or car == 'audi')\nprint(car == 'bmw')\nprint('subaru' in ['subaru'])\nprint('bmw' in ['subaru'])\nprint(car.title() == 'Subaru')\nprint(len(car) > 3)\nprint(car.startswith('s'))\n", "True\nFalse\nTrue\nTrue\nFalse\nTrue\nFalse\nTrue\nTrue\nTrue\n"),
    "5-2": ("name = 'Ada'\nprint(name.lower() == 'ada')\nprint(name.lower() == 'bob')\nprint(5 > 3)\nprint(3 > 5)\nprint(5 >= 5)\nprint(2 <= 1)\nprint('a' in 'Ada')\nprint('z' in 'Ada')\nprint(name and True)\nprint(len(name) == 3)\n", "True\nFalse\nTrue\nFalse\nTrue\nFalse\nTrue\nFalse\nAda\nTrue\n"),
    "5-3": ("alien_color = 'green'\nif alien_color == 'green':\n    print('5 points')\n", "5 points\n"),
    "5-4": ("alien_color = 'yellow'\nif alien_color == 'green':\n    print('5')\nelse:\n    print('10')\n", "10\n"),
    "5-5": ("alien_color = 'red'\nif alien_color == 'green':\n    print('5')\nelif alien_color == 'yellow':\n    print('10')\nelse:\n    print('15')\n", "15\n"),
    "5-6": ("age = 12\nif age < 2:\n    print('baby')\nelif age < 4:\n    print('toddler')\nelif age < 13:\n    print('kid')\nelse:\n    print('adult')\n", "kid\n"),
    "5-7": ("fruits = ['apple', 'banana']\nif 'apple' in fruits:\n    print('Apple found')\nif 'mango' not in fruits:\n    print('No mango')\nprint('done')\n", "Apple found\nNo mango\ndone\n"),
    "5-8": ("users = ['admin', 'ada', 'bob']\nfor user in users:\n    if user == 'admin':\n        print('Hello admin')\n    else:\n        print(f'Hello {user}')\n", "Hello admin\nHello ada\nHello bob\n"),
    "5-9": ("users = []\nif users:\n    print('hi')\nelse:\n    print('We need users!')\n", "We need users!\n"),
    "5-10": ("name = 'john'\nif name == 'john':\n    print('change username')\nelse:\n    print('available')\n", "change username\n"),
    "5-11": ("for n in range(1, 10):\n    if n == 1:\n        print('1st')\n    elif n == 2:\n        print('2nd')\n    else:\n        print(f'{n}th')\n", "1st\n2nd\n3th\n4th\n5th\n6th\n7th\n8th\n9th\n"),
    "5-12": ("age = 18\nif age >= 18:\n    print('adult')\n", "adult\n"),
    "5-13": ("# Ideas: build a quiz app and a data explorer.\nprint('ideas recorded')\n", "ideas recorded\n"),
}


def render_grader(exercise_id: str, spec: dict) -> str:
    title = exercise_id.replace("-", " ")
    fail_msg = spec.get("fail_msg", "Your solution does not meet the exercise requirements yet.")
    hint = spec.get("hint")
    lines = [
        f'"""Exercise {title} grader."""',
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
    lines.append(f"        min_lines={spec.get('min_lines', 1)},")
    lines.append(f"        fail_msg={fail_msg!r},")
    if hint:
        lines.append(f"        hint={hint!r},")
    lines.append("    )")
    lines.append("")
    return "\n".join(lines)


def chapter_for(exercise_id: str) -> str:
    return f"ch{int(exercise_id.split('-')[0]):02d}"


def main() -> None:
    course = json.loads((ROOT / "content" / "course.json").read_text(encoding="utf-8"))
    exercise_ids: list[str] = []
    for chapter in course["parts"][0]["chapters"]:
        if chapter["id"] in (3, 4, 5):
            exercise_ids.extend(entry["id"] for entry in chapter["exercises"])

    missing_specs = [eid for eid in exercise_ids if eid not in SPECS]
    if missing_specs:
        raise SystemExit(f"Missing grader specs for: {missing_specs}")

    for exercise_id in exercise_ids:
        chapter = chapter_for(exercise_id)
        out_dir = GRADERS / chapter
        out_dir.mkdir(parents=True, exist_ok=True)
        filename = f"ex_{exercise_id.replace('-', '_')}.py"
        (out_dir / filename).write_text(render_grader(exercise_id, SPECS[exercise_id]), encoding="utf-8")
        print(f"wrote {chapter}/{filename}")

    test_lines = [
        "import importlib.util",
        "from pathlib import Path",
        "",
        "BACKEND_ROOT = Path(__file__).resolve().parents[2]",
        "",
        "SAMPLES = [",
    ]
    for exercise_id in exercise_ids:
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
            "def test_ch03_through_ch05_graders_pass_samples() -> None:",
            "    for path, code, stdout in SAMPLES:",
            "        grader = _load(path)",
            "        result = grader.grade(stdout, \"\", code)",
            "        assert result[\"passed\"] is True, f\"{path} should pass: {result}\"",
            "",
            "",
            "def test_ch03_through_ch05_graders_fail_empty_code() -> None:",
            "    for path, _, _ in SAMPLES:",
            "        grader = _load(path)",
            "        result = grader.grade(\"\", \"\", \"\")",
            "        assert result[\"passed\"] is False, f\"{path} should fail empty code\"",
            "",
        ]
    )
    test_path = BACKEND / "tests" / "graders" / "test_ch03_through_ch05_graders.py"
    test_path.write_text("\n".join(test_lines) + "\n", encoding="utf-8")
    print(f"wrote {test_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()