"""Generate grader modules and tests for chapters 6-8."""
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
    # Chapter 6 — Dictionaries
    "6-1": {"required_all": ("{", "print"), "min_lines": 2},
    "6-2": {"required_all": ("{", "print"), "min_lines": 2},
    "6-3": {"required_all": ("{", "print"), "min_lines": 3},
    "6-4": {"required_all": ("{", "print"), "min_lines": 5},
    "6-5": {"required_all": ("{", "print"), "min_lines": 2},
    "6-6": {"required_all": ("for", "print"), "required_any": ("if", "in "), "min_lines": 1},
    "6-7": {"required_all": ("[", "{", "print"), "min_lines": 2},
    "6-8": {"required_all": ("{", "print"), "min_lines": 2},
    "6-9": {"required_all": ("{", "print"), "min_lines": 2},
    "6-10": {"required_all": (".items(", "print"), "min_lines": 2},
    "6-11": {"required_all": ("{", "print"), "min_lines": 2},
    "6-12": {"required_all": (".items(", "for", "print"), "min_lines": 2},
    # Chapter 7 — User Input and while Loops
    "7-1": {"required_all": ("input(", "print"), "min_lines": 1},
    "7-2": {"required_all": ("input(", "print", "if"), "min_lines": 1},
    "7-3": {"required_all": ("input(", "print"), "min_lines": 1},
    "7-4": {"required_all": ("input(", "while", "print"), "min_lines": 1},
    "7-5": {"required_all": ("input(", "while", "if", "print"), "min_lines": 1},
    "7-6": {"required_all": ("input(", "while", "print"), "min_lines": 1},
    "7-7": {"required_all": ("while",), "min_lines": 0},
    "7-8": {"required_all": ("while", "print"), "min_lines": 1},
    "7-9": {"required_all": ("while", "remove"), "min_lines": 1},
    "7-10": {"required_all": ("input(", "while", "print"), "min_lines": 1},
    # Chapter 8 — Functions
    "8-1": {"required_all": ("def ", "print"), "min_lines": 1},
    "8-2": {"required_all": ("def ", "print"), "min_lines": 1},
    "8-3": {"required_all": ("def ", "print"), "min_lines": 1},
    "8-4": {"required_all": ("def ", "print"), "required_any": ("=", "def "), "min_lines": 1},
    "8-5": {"required_all": ("def ", "print"), "min_lines": 1},
    "8-6": {"required_all": ("def ", "return"), "min_lines": 1},
    "8-7": {"required_all": ("def ", "return", "print"), "min_lines": 1},
    "8-8": {"required_all": ("def ", "input(", "while", "print"), "min_lines": 1},
    "8-9": {"required_all": ("def ", "for", "print"), "min_lines": 1},
    "8-10": {"required_all": ("def ", "for"), "min_lines": 0},
    "8-11": {"required_all": ("def ", "[:]"), "min_lines": 1},
    "8-12": {"required_all": ("def ", "print"), "required_any": ("*", "*items"), "min_lines": 1},
    "8-13": {"required_all": ("def ", "print"), "min_lines": 1},
    "8-14": {"required_all": ("def ", "return", "**"), "min_lines": 1},
    "8-15": {"required_all": ("while", "print"), "min_lines": 1},
    "8-16": {"required_all": ("import",), "min_lines": 0},
    "8-17": {"required_all": ("def ", "print"), "min_lines": 1},
}

SAMPLES: dict[str, tuple[str, str]] = {
    "6-1": (
        "person = {'first_name': 'Ada', 'last_name': 'Lovelace', 'age': 36, 'city': 'London'}\n"
        "print(person['first_name'])\nprint(person['last_name'])\nprint(person['age'])\n",
        "Ada\nLovelace\n36\n",
    ),
    "6-2": (
        "nums = {'ada': 7, 'bob': 42}\nfor name, number in nums.items():\n    print(f\"{name}: {number}\")\n",
        "ada: 7\nbob: 42\n",
    ),
    "6-3": (
        "glossary = {'variable': 'A name for a value', 'function': 'A reusable block', 'loop': 'Repeated code'}\n"
        "for term, meaning in glossary.items():\n    print(f\"{term}: {meaning}\")\n",
        "variable: A name for a value\nfunction: A reusable block\nloop: Repeated code\n",
    ),
    "6-4": (
        "glossary = {'if': 'a', 'list': 'b', 'tuple': 'c', 'dict': 'd', 'set': 'e'}\n"
        "for term, meaning in glossary.items():\n    print(term, meaning)\n",
        "if a\nlist b\ntuple c\ndict d\nset e\n",
    ),
    "6-5": (
        "rivers = {'nile': 'egypt', 'amazon': 'brazil', 'mississippi': 'usa'}\n"
        "for river, country in rivers.items():\n    print(f\"The {river.title()} runs through {country.title()}.\")\n",
        "The Nile runs through Egypt.\nThe Amazon runs through Brazil.\nThe Mississippi runs through Usa.\n",
    ),
    "6-6": (
        "favorite_languages = {'jen': 'python', 'sarah': 'c'}\n"
        "people = ['jen', 'edward']\n"
        "for person in people:\n"
        "    if person in favorite_languages:\n"
        "        print(f\"Thanks {person.title()} for responding.\")\n"
        "    else:\n"
        "        print(f\"{person.title()}, please take our poll!\")\n",
        "Thanks Jen for responding.\nEdward, please take our poll!\n",
    ),
    "6-7": (
        "people = [{'name': 'Ada', 'age': 36}, {'name': 'Bob', 'age': 25}]\n"
        "for person in people:\n    print(person['name'], person['age'])\n",
        "Ada 36\nBob 25\n",
    ),
    "6-8": (
        "pets = {'dog': 'willie', 'cat': 'whiskers', 'fish': 'goldie'}\n"
        "for animal, name in pets.items():\n    print(f\"{animal}: {name}\")\n",
        "dog: willie\ncat: whiskers\nfish: goldie\n",
    ),
    "6-9": (
        "places = {'ada': ['paris'], 'bob': ['tokyo', 'nyc']}\n"
        "for person, favorites in places.items():\n    print(person, favorites)\n",
        "ada ['paris']\nbob ['tokyo', 'nyc']\n",
    ),
    "6-10": (
        "nums = {'ada': 7, 'bob': 42}\nfor name, number in nums.items():\n    print(name, number)\n",
        "ada 7\nbob 42\n",
    ),
    "6-11": (
        "cities = {'france': ['paris'], 'japan': ['tokyo', 'osaka']}\n"
        "for country, city_list in cities.items():\n    print(country, city_list)\n",
        "france ['paris']\njapan ['tokyo', 'osaka']\n",
    ),
    "6-12": (
        "cities = {'uk': ['london', 'manchester']}\n"
        "for country, city_list in cities.items():\n"
        "    for city in city_list:\n"
        "        print(f\"{city.title()} is in {country.title()}.\")\n",
        "London is in Uk.\nManchester is in Uk.\n",
    ),
    "7-7": ("while True:\n    print('running')\n    break\n", "running\n"),
    "7-8": (
        "sandwiches = ['tuna', 'ham']\n"
        "while sandwiches:\n"
        "    current = sandwiches.pop()\n"
        "    print(f\"I made your {current} sandwich.\")\n"
        "print('No more sandwiches.')\n",
        "I made your ham sandwich.\nI made your tuna sandwich.\nNo more sandwiches.\n",
    ),
    "7-9": (
        "orders = ['pastrami', 'tuna', 'pastrami', 'veggie']\n"
        "while 'pastrami' in orders:\n    orders.remove('pastrami')\n"
        "while orders:\n    print(f\"Making {orders.pop()} sandwich.\")\n",
        "Making veggie sandwich.\nMaking tuna sandwich.\n",
    ),
    "8-1": (
        "def display_message():\n    print('Learning functions!')\n\ndisplay_message()\n",
        "Learning functions!\n",
    ),
    "8-2": (
        "def favorite_book(title):\n    print(f'One favorite is {title}.')\n\nfavorite_book('Alice')\n",
        "One favorite is Alice.\n",
    ),
    "8-3": (
        "def make_shirt(size, message):\n    print(size, message)\n\nmake_shirt('L', 'Hi')\n",
        "L Hi\n",
    ),
    "8-4": (
        "def make_shirt(size, message='I love Python'):\n    print(size, message)\n"
        "make_shirt('M')\nmake_shirt('S', 'Hello')\n",
        "M I love Python\nS Hello\n",
    ),
    "8-5": (
        "def describe_city(city, country='Iceland'):\n    print(f'{city} is in {country}.')\n"
        "describe_city('Reykjavik')\ndescribe_city('London', 'UK')\n",
        "Reykjavik is in Iceland.\nLondon is in UK.\n",
    ),
    "8-6": (
        "def city_country(city, country):\n    return f'{city}, {country}'\n"
        "print(city_country('santiago', 'chile'))\n",
        "santiago, chile\n",
    ),
    "8-7": (
        "def make_album(artist, title, tracks=None):\n"
        "    album = {'artist': artist, 'title': title}\n"
        "    if tracks:\n        album['tracks'] = tracks\n"
        "    return album\n"
        "print(make_album('a', 'b'))\nprint(make_album('c', 'd', 9))\n",
        "{'artist': 'a', 'title': 'b'}\n{'artist': 'c', 'title': 'd', 'tracks': 9}\n",
    ),
    "8-9": (
        "def show_magicians(names):\n    for name in names:\n        print(name)\n"
        "show_magicians(['ada', 'bob'])\n",
        "ada\nbob\n",
    ),
    "8-10": (
        "def make_great(names):\n    for i, name in enumerate(names):\n        names[i] = name + ' the Great'\n"
        "magicians = ['ada']\nmake_great(magicians)\n",
        "",
    ),
    "8-11": (
        "def make_great(names):\n    return [n + ' the Great' for n in names]\n"
        "original = ['ada']\ncopy = original[:]\ngreat = make_great(copy)\n"
        "print(original)\nprint(great)\n",
        "['ada']\n['ada the Great']\n",
    ),
    "8-12": (
        "def make_sandwich(*items):\n    print('Making sandwich with:', items)\n"
        "make_sandwich('tuna', 'lettuce')\n",
        "Making sandwich with: ('tuna', 'lettuce')\n",
    ),
    "8-13": (
        "def build_profile(first, last, **info):\n    profile = {'first': first, 'last': last}\n"
        "    profile.update(info)\n    return profile\n"
        "print(build_profile('ada', 'lovelace', location='london'))\n",
        "{'first': 'ada', 'last': 'lovelace', 'location': 'london'}\n",
    ),
    "8-14": (
        "def make_car(manufacturer, model, **options):\n"
        "    car = {'manufacturer': manufacturer, 'model': model}\n"
        "    car.update(options)\n    return car\n"
        "print(make_car('subaru', 'outback', color='blue'))\n",
        "{'manufacturer': 'subaru', 'model': 'outback', 'color': 'blue'}\n",
    ),
    "8-15": (
        "designs = ['phone case', 'statue']\ncompleted = []\n"
        "while designs:\n    current = designs.pop()\n    print(f'Printing {current}')\n"
        "    completed.append(current)\n",
        "Printing statue\nPrinting phone case\n",
    ),
    "8-16": ("# would import pizza module in full project\nimport math\nprint(math.sqrt(16))\n", "4.0\n"),
    "8-17": (
        "def greet(name):\n    print(f'Hello, {name}!')\n\ngreet('Ada')\n",
        "Hello, Ada!\n",
    ),
}

INPUT_SAMPLES: dict[str, tuple[str, str]] = {
    "7-1": (
        'car = input("What car? ")\nprint(f"Let me find you a {car}.")\n',
        "Subaru\n",
    ),
    "7-2": (
        'people = int(input("How many people? "))\n'
        'if people > 8:\n    print("You will have to wait.")\n'
        'else:\n    print("Your table is ready.")\n',
        "8\n",
    ),
    "7-3": (
        'number = int(input("Enter a number: "))\nprint(number % 10 == 0)\n',
        "10\n",
    ),
    "7-4": (
        'prompt = "Enter topping (quit to finish): "\n'
        'while True:\n'
        '    topping = input(prompt)\n'
        '    if topping == "quit":\n'
        '        break\n'
        '    print(f"I will add {topping} to your pizza.")\n',
        "pepperoni\nmushrooms\nquit\n",
    ),
    "7-5": (
        'prompt = "Enter your age (quit to stop): "\n'
        'while True:\n'
        '    age = input(prompt)\n'
        '    if age == "quit":\n'
        '        break\n'
        '    age = int(age)\n'
        '    if age < 3:\n'
        '        print("Your ticket is free.")\n'
        '    elif age < 12:\n'
        '        print("Your ticket is $10.")\n'
        '    else:\n'
        '        print("Your ticket is $15.")\n',
        "12\n3\nquit\n",
    ),
    "7-6": (
        'prompt = "Enter yes, no, or quit: "\n'
        'while True:\n'
        '    answer = input(prompt)\n'
        '    if answer == "quit":\n'
        '        break\n'
        '    print(f"You entered {answer}.")\n',
        "yes\nno\nquit\n",
    ),
    "7-10": (
        'while True:\n'
        '    place = input("Dream vacation? ")\n'
        '    if place == "quit":\n'
        '        break\n'
        '    print(f"You would like to visit {place}.")\n',
        "Hawaii\nquit\n",
    ),
    "8-8": (
        'def make_album(artist, title, tracks=None):\n'
        '    album = {"artist": artist, "title": title}\n'
        '    if tracks:\n        album["tracks"] = tracks\n'
        '    return album\n'
        'while True:\n'
        '    artist = input("Artist name (quit to stop): ")\n'
        '    if artist == "quit":\n'
        '        break\n'
        '    title = input("Album title: ")\n'
        '    print(make_album(artist, title))\n',
        "The Beatles\nAbbey Road\nquit\n",
    ),
}

INPUT_STDOUT: dict[str, str] = {
    "7-1": "What car? Let me find you a Subaru.\n",
    "7-2": "How many people? Your table is ready.\n",
    "7-3": "Enter a number: True\n",
    "7-4": (
        "Enter topping (quit to finish): I will add pepperoni to your pizza.\n"
        "Enter topping (quit to finish): I will add mushrooms to your pizza.\n"
        "Enter topping (quit to finish): "
    ),
    "7-5": (
        "Enter your age (quit to stop): Your ticket is $15.\n"
        "Enter your age (quit to stop): Your ticket is free.\n"
        "Enter your age (quit to stop): "
    ),
    "7-6": (
        "Enter yes, no, or quit: You entered yes.\n"
        "Enter yes, no, or quit: You entered no.\n"
        "Enter yes, no, or quit: "
    ),
    "7-10": "Dream vacation? You would like to visit Hawaii.\nDream vacation? ",
    "8-8": (
        "Artist name (quit to stop): Album title: "
        "{'artist': 'The Beatles', 'title': 'Abbey Road'}\n"
        "Artist name (quit to stop): "
    ),
}


def render_grader(exercise_id: str, spec: dict) -> str:
    fail_msg = spec.get("fail_msg", "Your solution does not meet the exercise requirements yet.")
    hint = spec.get("hint")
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
        if chapter["id"] in (6, 7, 8):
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
        "import sys",
        "from pathlib import Path",
        "",
        "BACKEND_ROOT = Path(__file__).resolve().parents[2]",
        "sys.path.insert(0, str(BACKEND_ROOT))",
        "from app.services.executor import PythonExecutor",
        "",
        "SAMPLES = [",
    ]
    for exercise_id in exercise_ids:
        if exercise_id in INPUT_SAMPLES:
            continue
        chapter = chapter_for(exercise_id)
        name = f"ex_{exercise_id.replace('-', '_')}"
        code, stdout = SAMPLES[exercise_id]
        test_lines.append(f"    (\"{chapter}/{name}.py\", {code!r}, {stdout!r}),")

    test_lines.append("]")
    test_lines.append("")
    test_lines.append("INPUT_SAMPLES = [")
    for exercise_id, (code, stdin) in INPUT_SAMPLES.items():
        chapter = chapter_for(exercise_id)
        name = f"ex_{exercise_id.replace('-', '_')}"
        stdout = INPUT_STDOUT[exercise_id]
        test_lines.append(
            f"    (\"{chapter}/{name}.py\", {code!r}, {stdin!r}, {stdout!r}),"
        )
    test_lines.append("]")
    test_lines.extend(
        [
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
            "def test_ch06_through_ch08_graders_pass_samples() -> None:",
            "    for path, code, stdout in SAMPLES:",
            "        grader = _load(path)",
            "        result = grader.grade(stdout, \"\", code)",
            "        assert result[\"passed\"] is True, f\"{path} should pass: {result}\"",
            "",
            "",
            "def test_ch06_through_ch08_graders_fail_empty_code() -> None:",
            "    for path, _, _ in SAMPLES:",
            "        grader = _load(path)",
            "        result = grader.grade(\"\", \"\", \"\")",
            "        assert result[\"passed\"] is False, f\"{path} should fail empty code\"",
            "",
            "",
            "def test_input_exercises_grade_with_stdin() -> None:",
            "    executor = PythonExecutor()",
            "    for path, code, stdin, _expected in INPUT_SAMPLES:",
            "        grader = _load(path)",
            "        result = executor.execute(code, stdin)",
            "        assert result.exit_code == 0, f\"{path} execution failed: {result.stderr}\"",
            "        graded = grader.grade(result.stdout, result.stderr, code)",
            "        assert graded[\"passed\"] is True, f\"{path} should pass with stdin: {graded}\"",
            "",
            "",
            "def test_input_exercises_use_configured_stdin_lines() -> None:",
            "    import json",
            "    import sys",
            "",
            "    sys.path.insert(0, str(BACKEND_ROOT.parent / \"scripts\"))",
            "    import extract_pdf",
            "",
            "    content_root = BACKEND_ROOT.parent / \"content\" / \"exercises\"",
            "    for exercise_id, stdin_lines in extract_pdf.INPUT_EXERCISES.items():",
            "        data = json.loads((content_root / f\"{exercise_id}.json\").read_text(encoding=\"utf-8\"))",
            "        assert data[\"requires_input\"] is True",
            "        assert data[\"stdin_lines\"] == stdin_lines",
            "",
        ]
    )
    test_path = BACKEND / "tests" / "graders" / "test_ch06_through_ch08_graders.py"
    test_path.write_text("\n".join(test_lines) + "\n", encoding="utf-8")
    print(f"wrote {test_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()