"""Generate grader modules and tests for chapters 9-11."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACKEND = ROOT / "backend"
GRADERS = BACKEND / "graders"
EXERCISES = ROOT / "content" / "exercises"

IMPORT_BLOCK = '''import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from graders._util import basic_grade
'''

UNITTEST_IMPORT_BLOCK = '''import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from graders._util import unittest_grade
'''

SPECS: dict[str, dict] = {
    # Chapter 9 — Classes
    "9-1": {"required_all": ("class Restaurant", "__init__", "describe_restaurant", "open_restaurant", "print"), "min_lines": 1},
    "9-2": {"required_all": ("class Restaurant", "describe_restaurant"), "min_lines": 1},
    "9-3": {"required_all": ("class User", "describe_user", "greet_user"), "min_lines": 1},
    "9-4": {"required_all": ("number_served", "set_number_served", "increment_number_served"), "min_lines": 1},
    "9-5": {"required_all": ("login_attempts", "increment_login_attempts", "reset_login_attempts"), "min_lines": 1},
    "9-6": {"required_all": ("class IceCreamStand", "flavors"), "required_any": ("Restaurant", "describe_restaurant"), "min_lines": 1},
    "9-7": {"required_all": ("class Admin", "privileges", "show_privileges"), "required_any": ("User", "class User"), "min_lines": 1},
    "9-8": {"required_all": ("class Privileges", "show_privileges", "privileges"), "min_lines": 1},
    "9-9": {"required_all": ("upgrade_battery", "get_range"), "required_any": ("Battery", "class Battery"), "min_lines": 1},
    "9-10": {"required_all": ("import", "Restaurant"), "min_lines": 1},
    "9-11": {"required_all": ("import", "Admin", "show_privileges"), "min_lines": 1},
    "9-12": {"required_all": ("import", "Admin", "show_privileges"), "min_lines": 1},
    "9-13": {"required_all": ("OrderedDict",), "min_lines": 1},
    "9-14": {"required_all": ("class Die", "roll_die"), "required_any": ("randint", "random"), "min_lines": 1},
    "9-15": {"required_any": ("import", "#", "collections", "random"), "min_lines": 0, "fail_msg": "Explore a standard-library module and note what you learned."},
    # Chapter 10 — Files and Exceptions
    "10-1": {"required_all": ("open(", "read", "print"), "required_any": ("with ", "for "), "min_lines": 1},
    "10-2": {"required_all": ("replace(", "open(", "print"), "min_lines": 1},
    "10-3": {"required_all": ("input(", "open(", "write"), "min_lines": 0},
    "10-4": {"required_all": ("while", "input(", "open(", "write"), "min_lines": 0},
    "10-5": {"required_all": ("while", "input(", "open(", "write"), "min_lines": 0},
    "10-6": {"required_all": ("input(", "try", "except", "print"), "required_any": ("TypeError", "ValueError", "int("), "min_lines": 1},
    "10-7": {"required_all": ("while", "input(", "try", "except"), "min_lines": 1},
    "10-8": {"required_all": ("try", "except", "open(", "print"), "required_any": ("FileNotFoundError", "FileNotFound"), "min_lines": 1},
    "10-9": {"required_all": ("try", "except", "open("), "required_any": ("pass", "FileNotFound"), "min_lines": 0},
    "10-10": {"required_all": ("open(", "read", "count("), "min_lines": 1},
    "10-11": {"required_all": ("json", "input(", "dump"), "min_lines": 1},
    "10-12": {"required_all": ("json", "input("), "required_any": ("dump", "load"), "min_lines": 1},
    "10-13": {"required_all": ("json", "input("), "required_any": ("load", "dump"), "min_lines": 1},
    # Chapter 11 — Testing (unittest style)
    "11-1": {
        "kind": "unittest",
        "required_all": ("def city_country", "unittest", "TestCase"),
        "test_methods": ("test_city_country",),
        "min_lines": 0,
    },
    "11-2": {
        "kind": "unittest",
        "required_all": ("def city_country", "unittest", "TestCase"),
        "test_methods": ("test_city_country", "test_city_country_population"),
        "min_lines": 0,
    },
    "11-3": {
        "kind": "unittest",
        "required_all": ("class Employee", "def give_raise", "unittest", "TestCase"),
        "test_methods": ("test_give_default_raise", "test_give_custom_raise"),
        "required_any": ("setUp", "set_up"),
        "min_lines": 0,
    },
}

SAMPLES: dict[str, tuple[str, str]] = {
    "9-1": (
        "class Restaurant:\n"
        "    def __init__(self, name, cuisine):\n"
        "        self.restaurant_name = name\n"
        "        self.cuisine_type = cuisine\n"
        "    def describe_restaurant(self):\n"
        "        print(self.restaurant_name, self.cuisine_type)\n"
        "    def open_restaurant(self):\n"
        "        print('Open')\n"
        "r = Restaurant('The Place', 'Italian')\n"
        "print(r.restaurant_name)\nprint(r.cuisine_type)\n"
        "r.describe_restaurant()\nr.open_restaurant()\n",
        "The Place\nItalian\nThe Place Italian\nOpen\n",
    ),
    "9-2": (
        "class Restaurant:\n"
        "    def __init__(self, name, cuisine):\n"
        "        self.restaurant_name = name\n"
        "        self.cuisine_type = cuisine\n"
        "    def describe_restaurant(self):\n"
        "        print(self.restaurant_name, self.cuisine_type)\n"
        "for args in [('A', 'x'), ('B', 'y'), ('C', 'z')]:\n"
        "    Restaurant(*args).describe_restaurant()\n",
        "A x\nB y\nC z\n",
    ),
    "9-3": (
        "class User:\n"
        "    def __init__(self, first, last, location):\n"
        "        self.first_name = first\n"
        "        self.last_name = last\n"
        "        self.location = location\n"
        "    def describe_user(self):\n"
        "        print(self.first_name, self.last_name, self.location)\n"
        "    def greet_user(self):\n"
        "        print(f'Hi {self.first_name}')\n"
        "for u in [User('Ada', 'L', 'London'), User('Bob', 'S', 'NYC')]:\n"
        "    u.describe_user()\n    u.greet_user()\n",
        "Ada L London\nHi Ada\nBob S NYC\nHi Bob\n",
    ),
    "9-4": (
        "class Restaurant:\n"
        "    def __init__(self, name, cuisine):\n"
        "        self.restaurant_name = name\n"
        "        self.cuisine_type = cuisine\n"
        "        self.number_served = 0\n"
        "    def set_number_served(self, n):\n"
        "        self.number_served = n\n"
        "    def increment_number_served(self, n):\n"
        "        self.number_served += n\n"
        "r = Restaurant('Cafe', 'French')\n"
        "print(r.number_served)\n"
        "r.set_number_served(100)\nprint(r.number_served)\n"
        "r.increment_number_served(12)\nprint(r.number_served)\n",
        "0\n100\n112\n",
    ),
    "9-5": (
        "class User:\n"
        "    def __init__(self, name):\n"
        "        self.name = name\n"
        "        self.login_attempts = 0\n"
        "    def increment_login_attempts(self):\n"
        "        self.login_attempts += 1\n"
        "    def reset_login_attempts(self):\n"
        "        self.login_attempts = 0\n"
        "u = User('ada')\n"
        "u.increment_login_attempts()\n"
        "u.increment_login_attempts()\n"
        "print(u.login_attempts)\n"
        "u.reset_login_attempts()\n"
        "print(u.login_attempts)\n",
        "2\n0\n",
    ),
    "9-6": (
        "class Restaurant:\n"
        "    def __init__(self, name, cuisine):\n"
        "        self.restaurant_name = name\n"
        "        self.cuisine_type = cuisine\n"
        "class IceCreamStand(Restaurant):\n"
        "    def __init__(self, name, cuisine):\n"
        "        super().__init__(name, cuisine)\n"
        "        self.flavors = ['vanilla', 'chocolate']\n"
        "    def show_flavors(self):\n"
        "        print(self.flavors)\n"
        "IceCreamStand('Sweet', 'dessert').show_flavors()\n",
        "['vanilla', 'chocolate']\n",
    ),
    "9-7": (
        "class User:\n"
        "    def __init__(self, name):\n"
        "        self.name = name\n"
        "class Admin(User):\n"
        "    def __init__(self, name):\n"
        "        super().__init__(name)\n"
        "        self.privileges = ['can add post', 'can delete post']\n"
        "    def show_privileges(self):\n"
        "        print(self.privileges)\n"
        "Admin('ada').show_privileges()\n",
        "['can add post', 'can delete post']\n",
    ),
    "9-8": (
        "class Privileges:\n"
        "    def __init__(self, privileges):\n"
        "        self.privileges = privileges\n"
        "    def show_privileges(self):\n"
        "        print(self.privileges)\n"
        "class Admin:\n"
        "    def __init__(self):\n"
        "        self.privileges = Privileges(['can ban user'])\n"
        "    def show_privileges(self):\n"
        "        self.privileges.show_privileges()\n"
        "Admin().show_privileges()\n",
        "['can ban user']\n",
    ),
    "9-9": (
        "class Battery:\n"
        "    def __init__(self, size=40):\n"
        "        self.battery_size = size\n"
        "    def upgrade_battery(self):\n"
        "        if self.battery_size != 85:\n"
        "            self.battery_size = 85\n"
        "    def get_range(self):\n"
        "        print(self.battery_size)\n"
        "b = Battery()\n"
        "b.get_range()\n"
        "b.upgrade_battery()\n"
        "b.get_range()\n",
        "40\n85\n",
    ),
    "9-10": (
        "with open('restaurant.py', 'w') as f:\n"
        "    f.write('''class Restaurant:\\n"
        "    def __init__(self, name, cuisine):\\n"
        "        self.restaurant_name = name\\n"
        "        self.cuisine_type = cuisine\\n"
        "    def describe_restaurant(self):\\n"
        "        print(self.restaurant_name)\\n''')\n"
        "from restaurant import Restaurant\n"
        "Restaurant('Cafe', 'Thai').describe_restaurant()\n",
        "Cafe\n",
    ),
    "9-11": (
        "with open('admin.py', 'w') as f:\n"
        "    f.write('''class User:\\n"
        "    def __init__(self, name):\\n"
        "        self.name = name\\n"
        "class Privileges:\\n"
        "    def __init__(self, items):\\n"
        "        self.privileges = items\\n"
        "    def show_privileges(self):\\n"
        "        print(self.privileges)\\n"
        "class Admin(User):\\n"
        "    def __init__(self, name):\\n"
        "        super().__init__(name)\\n"
        "        self.privileges = Privileges([\"can edit\"])\\n"
        "    def show_privileges(self):\\n"
        "        self.privileges.show_privileges()\\n''')\n"
        "from admin import Admin\n"
        "Admin('ada').show_privileges()\n",
        "['can edit']\n",
    ),
    "9-12": (
        "with open('user.py', 'w') as f:\n"
        "    f.write('class User:\\n    def __init__(self, name):\\n        self.name = name\\n')\n"
        "with open('privileges.py', 'w') as f:\n"
        "    f.write('''class Privileges:\\n    def show_privileges(self):\\n        print(\"ok\")\\n''')\n"
        "with open('admin.py', 'w') as f:\n"
        "    f.write('''from user import User\\nfrom privileges import Privileges\\n"
        "class Admin(User):\\n    def show_privileges(self):\\n        Privileges().show_privileges()\\n''')\n"
        "from admin import Admin\n"
        "Admin('ada').show_privileges()\n",
        "ok\n",
    ),
    "9-13": (
        "from collections import OrderedDict\n"
        "glossary = OrderedDict()\n"
        "for pair in [('if', 'a'), ('list', 'b')]:\n"
        "    glossary[pair[0]] = pair[1]\n"
        "for term, meaning in glossary.items():\n"
        "    print(term, meaning)\n",
        "if a\nlist b\n",
    ),
    "9-14": (
        "from random import randint\n"
        "class Die:\n"
        "    def __init__(self, sides=6):\n"
        "        self.sides = sides\n"
        "    def roll_die(self):\n"
        "        print(randint(1, self.sides))\n"
        "d6 = Die()\n"
        "for _ in range(3):\n    d6.roll_die()\n",
        "1\n",  # placeholder — grader checks structure, not exact output
    ),
    "9-15": (
        "# Explored collections.OrderedDict and random.randint.\n"
        "import collections\nprint('explored')\n",
        "explored\n",
    ),
    "10-1": (
        "lines = ['In Python you can print.\\n', 'In Python you can loop.\\n']\n"
        "with open('learning_python.txt', 'w') as f:\n"
        "    f.writelines(lines)\n"
        "with open('learning_python.txt') as f:\n"
        "    print(f.read(), end='')\n"
        "with open('learning_python.txt') as f:\n"
        "    for line in f:\n        print(line, end='')\n"
        "with open('learning_python.txt') as f:\n"
        "    stored = f.readlines()\n"
        "for line in stored:\n    print(line, end='')\n",
        "In Python you can print.\nIn Python you can loop.\n"
        "In Python you can print.\nIn Python you can loop.\n"
        "In Python you can print.\nIn Python you can loop.\n",
    ),
    "10-2": (
        "with open('learning_python.txt', 'w') as f:\n"
        "    f.write('I love Python.\\n')\n"
        "with open('learning_python.txt') as f:\n"
        "    for line in f:\n"
        "        print(line.replace('Python', 'C'), end='')\n",
        "I love C.\n",
    ),
    "10-8": (
        "files = ['cats.txt', 'dogs.txt']\n"
        "for name in files:\n"
        "    with open(name, 'w') as f:\n"
        "        f.write('willie\\nmimi\\n')\n"
        "for name in files:\n"
        "    try:\n"
        "        with open(name) as f:\n"
        "            print(f.read(), end='')\n"
        "    except FileNotFoundError:\n"
        "        print(f'Missing {name}')\n",
        "willie\nmimi\nwillie\nmimi\n",
    ),
    "10-9": (
        "for name in ['cats.txt', 'dogs.txt']:\n"
        "    try:\n"
        "        with open(name) as f:\n"
        "            print(f.read(), end='')\n"
        "    except FileNotFoundError:\n"
        "        pass\n",
        "",
    ),
    "10-10": (
        "text = 'The cat sat on the mat with the other animals.'\n"
        "with open('sample.txt', 'w') as f:\n"
        "    f.write(text)\n"
        "with open('sample.txt') as f:\n"
        "    content = f.read()\n"
        "print(content.lower().count('the'))\n",
        "2\n",
    ),
    "11-1": (
        "def city_country(city, country):\n"
        "    return f'{city.title()}, {country.title()}'\n\n"
        "import unittest\n\n"
        "class CityCountryTest(unittest.TestCase):\n"
        "    def test_city_country(self):\n"
        "        self.assertEqual(city_country('santiago', 'chile'), 'Santiago, Chile')\n\n"
        "unittest.main()\n",
        "",
    ),
    "11-2": (
        "def city_country(city, country, population=None):\n"
        "    result = f'{city.title()}, {country.title()}'\n"
        "    if population:\n"
        "        result += f' - population {population}'\n"
        "    return result\n\n"
        "import unittest\n\n"
        "class CityCountryTest(unittest.TestCase):\n"
        "    def test_city_country(self):\n"
        "        self.assertEqual(city_country('santiago', 'chile'), 'Santiago, Chile')\n"
        "    def test_city_country_population(self):\n"
        "        got = city_country('santiago', 'chile', population=5_000_000)\n"
        "        self.assertEqual(got, 'Santiago, Chile - population 5000000')\n\n"
        "unittest.main()\n",
        "",
    ),
    "11-3": (
        "class Employee:\n"
        "    def __init__(self, first, last, salary):\n"
        "        self.first = first\n"
        "        self.last = last\n"
        "        self.salary = salary\n"
        "    def give_raise(self, amount=5000):\n"
        "        self.salary += amount\n\n"
        "import unittest\n\n"
        "class EmployeeTest(unittest.TestCase):\n"
        "    def setUp(self):\n"
        "        self.employee = Employee('ada', 'lovelace', 50_000)\n"
        "    def test_give_default_raise(self):\n"
        "        self.employee.give_raise()\n"
        "        self.assertEqual(self.employee.salary, 55_000)\n"
        "    def test_give_custom_raise(self):\n"
        "        self.employee.give_raise(10_000)\n"
        "        self.assertEqual(self.employee.salary, 60_000)\n\n"
        "unittest.main()\n",
        "",
    ),
}

INPUT_SAMPLES: dict[str, tuple[str, str]] = {
    "10-6": (
        "try:\n"
        "    a = int(input('First: '))\n"
        "    b = int(input('Second: '))\n"
        "    print(a + b)\n"
        "except ValueError:\n"
        "    print('Please enter numbers only.')\n",
        "5\n3\n",
    ),
    "10-3": (
        "name = input('Name? ')\n"
        "with open('guest.txt', 'w') as f:\n"
        "    f.write(name)\n"
        "print('saved')\n",
        "Ada\n",
    ),
    "10-4": (
        "while True:\n"
        "    name = input('Name (quit to stop): ')\n"
        "    if name == 'quit':\n"
        "        break\n"
        "    with open('guest_book.txt', 'a') as f:\n"
        "        f.write(name + '\\n')\n"
        "    print(f'Hello, {name}!')\n",
        "Alice\nquit\n",
    ),
    "10-5": (
        "while True:\n"
        "    reason = input('Why do you like programming? ')\n"
        "    if reason == 'quit':\n"
        "        break\n"
        "    with open('poll.txt', 'a') as f:\n"
        "        f.write(reason + '\\n')\n"
        "    print('Thanks!')\n",
        "I love Python\nquit\n",
    ),
    "10-7": (
        "while True:\n"
        "    first = input('First number (q to quit): ')\n"
        "    if first == 'q':\n"
        "        break\n"
        "    second = input('Second number: ')\n"
        "    try:\n"
        "        print(int(first) + int(second))\n"
        "    except ValueError:\n"
        "        print('Please use numbers.')\n",
        "10\n5\nq\n",
    ),
    "10-11": (
        "import json\n"
        "number = int(input('Favorite number? '))\n"
        "with open('number.json', 'w') as f:\n"
        "    json.dump(number, f)\n"
        "print('saved')\n",
        "42\n",
    ),
    "10-12": (
        "import json\n"
        "from pathlib import Path\n"
        "path = Path('number.json')\n"
        "if path.exists():\n"
        "    with path.open() as f:\n"
        "        number = json.load(f)\n"
        "    print(f'I know your favorite number! It is {number}.')\n"
        "else:\n"
        "    number = int(input('Favorite number? '))\n"
        "    with path.open('w') as f:\n"
        "        json.dump(number, f)\n"
        "    print('saved')\n",
        "7\n",
    ),
    "10-13": (
        "import json\n"
        "username = 'ada'\n"
        "with open('username.json', 'w') as f:\n"
        "    json.dump(username, f)\n"
        "with open('username.json') as f:\n"
        "    stored = json.load(f)\n"
        "answer = input(f'Is {stored} your username? ')\n"
        "if answer.lower() == 'yes':\n"
        "    print(f'Welcome back, {stored}!')\n"
        "else:\n"
        "    new_name = input('Enter username: ')\n"
        "    with open('username.json', 'w') as f:\n"
        "        json.dump(new_name, f)\n"
        "    print(f'We will remember {new_name}.')\n",
        "yes\n",
    ),
}

INPUT_STDOUT: dict[str, str] = {
    "10-6": "First: Second: 8\n",
    "10-3": "Name? saved\n",
    "10-4": "Name (quit to stop): Hello, Alice!\nName (quit to stop): ",
    "10-5": "Why do you like programming? Thanks!\nWhy do you like programming? ",
    "10-7": "First number (q to quit): Second number: 15\nFirst number (q to quit): ",
    "10-11": "Favorite number? saved\n",
    "10-12": "Favorite number? saved\n",
    "10-13": "Is ada your username? Welcome back, ada!\n",
}

CH10_INPUT_EXERCISES: dict[str, list[str]] = {
    "10-3": ["Ada"],
    "10-4": ["Alice", "quit"],
    "10-5": ["I love Python", "quit"],
    "10-6": ["5", "3"],
    "10-7": ["10", "5", "q"],
    "10-11": ["42"],
    "10-12": ["7"],
    "10-13": ["yes"],
}


def render_grader(exercise_id: str, spec: dict) -> str:
    fail_msg = spec.get("fail_msg", "Your solution does not meet the exercise requirements yet.")
    hint = spec.get("hint")
    grade_fn = "unittest_grade" if spec.get("kind") == "unittest" else "basic_grade"
    import_block = UNITTEST_IMPORT_BLOCK if spec.get("kind") == "unittest" else IMPORT_BLOCK
    lines = [
        f'"""Exercise {exercise_id} grader."""',
        import_block.strip(),
        "",
        "def grade(stdout: str, stderr: str, code: str) -> dict:",
        f"    return {grade_fn}(",
        "        stdout, stderr, code,",
    ]
    if spec.get("required_all"):
        lines.append(f"        required_all={spec['required_all']!r},")
    if spec.get("required_any"):
        lines.append(f"        required_any={spec['required_any']!r},")
    if spec.get("test_methods"):
        lines.append(f"        test_methods={spec['test_methods']!r},")
    lines.append(f"        min_lines={spec.get('min_lines', 1)},")
    lines.append(f"        fail_msg={fail_msg!r},")
    if hint:
        lines.append(f"        hint={hint!r},")
    lines.append("    )")
    lines.append("")
    return "\n".join(lines)


def chapter_for(exercise_id: str) -> str:
    return f"ch{int(exercise_id.split('-')[0]):02d}"


def sync_input_exercise_metadata() -> None:
    for exercise_id, stdin_lines in CH10_INPUT_EXERCISES.items():
        path = EXERCISES / f"{exercise_id}.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["requires_input"] = True
        data["stdin_lines"] = stdin_lines
        path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    course = json.loads((ROOT / "content" / "course.json").read_text(encoding="utf-8"))
    exercise_ids: list[str] = []
    for chapter in course["parts"][0]["chapters"]:
        if chapter["id"] in (9, 10, 11):
            exercise_ids.extend(entry["id"] for entry in chapter["exercises"])

    missing_specs = [eid for eid in exercise_ids if eid not in SPECS]
    if missing_specs:
        raise SystemExit(f"Missing grader specs for: {missing_specs}")

    sync_input_exercise_metadata()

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
        if exercise_id not in SAMPLES:
            continue
        chapter = chapter_for(exercise_id)
        name = f"ex_{exercise_id.replace('-', '_')}"
        code, stdout = SAMPLES[exercise_id]
        test_lines.append(f"    (\"{chapter}/{name}.py\", {code!r}, {stdout!r}),")

    test_lines.append("]")
    test_lines.append("")
    test_lines.append("INPUT_SAMPLES = [")
    for exercise_id in exercise_ids:
        if exercise_id not in INPUT_SAMPLES:
            continue
        chapter = chapter_for(exercise_id)
        name = f"ex_{exercise_id.replace('-', '_')}"
        code, stdin = INPUT_SAMPLES[exercise_id]
        stdout = INPUT_STDOUT[exercise_id]
        test_lines.append(
            f"    (\"{chapter}/{name}.py\", {code!r}, {stdin!r}, {stdout!r}),"
        )
    test_lines.append("]")
    test_lines.extend(
        [
            "",
            "UNITTEST_SAMPLES = [",
        ]
    )
    for exercise_id in ("11-1", "11-2", "11-3"):
        chapter = chapter_for(exercise_id)
        name = f"ex_{exercise_id.replace('-', '_')}"
        code, _ = SAMPLES[exercise_id]
        test_lines.append(f"    (\"{chapter}/{name}.py\", {code!r}),")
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
            "def test_ch09_through_ch11_graders_pass_samples() -> None:",
            "    for path, code, stdout in SAMPLES:",
            "        grader = _load(path)",
            "        result = grader.grade(stdout, \"\", code)",
            "        assert result[\"passed\"] is True, f\"{path} should pass: {result}\"",
            "",
            "",
            "def test_ch09_through_ch11_graders_fail_empty_code() -> None:",
            "    for path, _, _ in SAMPLES:",
            "        grader = _load(path)",
            "        result = grader.grade(\"\", \"\", \"\")",
            "        assert result[\"passed\"] is False, f\"{path} should fail empty code\"",
            "",
            "",
            "def test_ch10_input_exercises_grade_with_stdin() -> None:",
            "    executor = PythonExecutor()",
            "    for path, code, stdin, _expected in INPUT_SAMPLES:",
            "        grader = _load(path)",
            "        result = executor.execute(code, stdin)",
            "        assert result.exit_code == 0, f\"{path} execution failed: {result.stderr}\"",
            "        graded = grader.grade(result.stdout, result.stderr, code)",
            "        assert graded[\"passed\"] is True, f\"{path} should pass with stdin: {graded}\"",
            "",
            "",
            "def test_ch11_unittest_exercises_run_tests() -> None:",
            "    executor = PythonExecutor()",
            "    for path, code in UNITTEST_SAMPLES:",
            "        grader = _load(path)",
            "        result = executor.execute(code)",
            "        assert result.exit_code == 0, f\"{path} execution failed: {result.stderr}\"",
            "        graded = grader.grade(result.stdout, result.stderr, code)",
            "        assert graded[\"passed\"] is True, f\"{path} should pass unittest run: {graded}\"",
            "        assert \"OK\" in result.stdout or \"OK\" in result.stderr, f\"{path} unittest output should report OK\"",
            "",
            "",
            "def test_all_part_i_grader_modules_exist() -> None:",
            "    import json",
            "",
            "    content_root = BACKEND_ROOT.parent / \"content\"",
            "    course = json.loads((content_root / \"course.json\").read_text(encoding=\"utf-8\"))",
            "    missing = []",
            "    for part in course[\"parts\"]:",
            "        for chapter in part[\"chapters\"]:",
            "            for entry in chapter.get(\"exercises\", []):",
            "                exercise = json.loads(",
            "                    (content_root / \"exercises\" / f\"{entry['id']}.json\").read_text(encoding=\"utf-8\")",
            "                )",
            "                grader_path = exercise[\"grader\"].get(\"path\")",
            "                if not grader_path:",
            "                    missing.append(entry[\"id\"])",
            "                    continue",
            "                full = BACKEND_ROOT / grader_path",
            "                if not full.exists():",
            "                    missing.append(entry[\"id\"])",
            "    assert not missing, f\"Missing grader modules for: {missing}\"",
            "",
        ]
    )
    test_path = BACKEND / "tests" / "graders" / "test_ch09_through_ch11_graders.py"
    test_path.write_text("\n".join(test_lines) + "\n", encoding="utf-8")
    print(f"wrote {test_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()