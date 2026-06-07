import importlib.util
from pathlib import Path

BACKEND_ROOT = Path(__file__).resolve().parents[2]

SAMPLES = [
    ("ch03/ex_3_1.py", "names = ['Ada', 'Bob', 'Chen']\nprint(names[0])\nprint(names[1])\nprint(names[2])\n", 'Ada\nBob\nChen\n'),
    ("ch03/ex_3_2.py", "names = ['Ada', 'Bob']\nfor name in names:\n    print(f'Hello, {name}!')\n", 'Hello, Ada!\nHello, Bob!\n'),
    ("ch03/ex_3_3.py", "items = ['car', 'bike', 'boat']\nfor item in items:\n    print(item)\n", 'car\nbike\nboat\n'),
    ("ch03/ex_3_4.py", "guests = ['Ada', 'Bob', 'Chen']\nfor g in guests:\n    print(f'Please come, {g}!')\n", 'Please come, Ada!\nPlease come, Bob!\nPlease come, Chen!\n'),
    ("ch03/ex_3_5.py", "guests = ['Ada', 'Bob']\nguests[0] = 'Zoe'\nguests.append('Chen')\nfor g in guests:\n    print(g)\n", 'Zoe\nBob\nChen\n'),
    ("ch03/ex_3_6.py", "guests = ['Ada', 'Bob']\nprint('Bigger table!')\nguests.insert(0, 'Zoe')\nguests.insert(2, 'Li')\nguests.append('Chen')\nfor g in guests:\n    print(g)\n", 'Bigger table!\nZoe\nAda\nLi\nBob\nChen\n'),
    ("ch03/ex_3_7.py", "guests = ['Ada', 'Bob', 'Chen', 'Dee']\nprint('Only two seats')\nwhile len(guests) > 2:\n    removed = guests.pop()\n    print(f'Sorry {removed}')\nfor g in guests:\n    print(f'Welcome {g}')\ndel guests[0]\ndel guests[0]\nprint(guests)\n", 'Only two seats\nSorry Dee\nSorry Chen\nWelcome Ada\nWelcome Bob\n[]\n'),
    ("ch03/ex_3_8.py", "places = ['Paris', 'Tokyo', 'Cairo', 'NYC', 'Rome']\nprint(places)\nprint(sorted(places))\nprint(places)\nplaces.reverse()\nprint(places)\nplaces.reverse()\nprint(places)\nplaces.sort()\nprint(places)\nplaces.sort(reverse=True)\nprint(places)\n", 'Paris\nTokyo\nCairo\nNYC\nRome\n'),
    ("ch03/ex_3_9.py", "guests = ['Ada', 'Bob', 'Chen']\nprint(f'Inviting {len(guests)} people.')\n", 'Inviting 3 people.\n'),
    ("ch03/ex_3_10.py", "cars = ['bmw', 'audi', 'toyota']\nprint(len(cars))\nprint(sorted(cars))\ncars.reverse()\nprint(cars)\n", '3\n'),
    ("ch03/ex_3_11.py", "names = ['Ada']\nprint(names[0])\n", 'Ada\n'),
    ("ch04/ex_4_1.py", "pizzas = ['pepperoni', 'cheese', 'veggie']\nfor p in pizzas:\n    print(f'I like {p} pizza.')\nprint('I really love pizza!')\n", 'I like pepperoni pizza.\nI like cheese pizza.\nI like veggie pizza.\nI really love pizza!\n'),
    ("ch04/ex_4_2.py", "animals = ['dog', 'cat', 'bird']\nfor a in animals:\n    print(a.title())\n", 'Dog\nCat\nBird\n'),
    ("ch04/ex_4_3.py", 'for n in range(1, 21):\n    print(n)\n', '1\n2\n3\n4\n5\n6\n7\n8\n9\n10\n11\n12\n13\n14\n15\n16\n17\n18\n19\n20\n'),
    ("ch04/ex_4_4.py", 'for n in range(1, 1_000_001):\n    print(n)\n    break\n', '1\n'),
    ("ch04/ex_4_5.py", 'print(min(range(1, 1_000_001)))\n', '1\n'),
    ("ch04/ex_4_6.py", 'for n in range(1, 20, 2):\n    print(n)\n', '1\n3\n5\n7\n9\n11\n13\n15\n17\n19\n'),
    ("ch04/ex_4_7.py", 'for n in range(3, 31, 3):\n    print(n)\n', '3\n6\n9\n12\n15\n18\n21\n24\n27\n30\n'),
    ("ch04/ex_4_8.py", 'cubes = [n**3 for n in range(1, 11)]\nfor c in cubes:\n    print(c)\n', '1\n8\n27\n64\n125\n216\n343\n512\n729\n1000\n'),
    ("ch04/ex_4_9.py", 'cubes = [n**3 for n in range(1, 11)]\nprint(cubes[:3])\n', '[1, 8, 27]\n'),
    ("ch04/ex_4_10.py", 'items = list(range(3))\nprint(items[:2])\nprint(items[1:])\n', '[0, 1]\n[1, 2]\n'),
    ("ch04/ex_4_11.py", "mine = ['a', 'b']\nfriend = mine[:]\nmine.append('c')\nfor p in mine:\n    print(p)\nfor p in friend:\n    print(p)\n", 'a\nb\nc\na\nb\n'),
    ("ch04/ex_4_12.py", "foods = ['pizza', 'salad']\nfor f in foods:\n    print(f)\nprint('done')\nfor f in foods:\n    print(f.upper())\n", 'pizza\nsalad\ndone\nPIZZA\nSALAD\n'),
    ("ch04/ex_4_13.py", "buffet = ('rice', 'beans', 'tofu')\nfor item in buffet:\n    print(item)\n", 'rice\nbeans\ntofu\n'),
    ("ch04/ex_4_14.py", "# PEP 8 recommends readable spacing.\nprint('styled')\n", 'styled\n'),
    ("ch04/ex_4_15.py", "# Review: clear names and comments help readability.\nprint('ok')\n", 'ok\n'),
    ("ch05/ex_5_1.py", "car = 'subaru'\nprint(car == 'subaru')\nprint(car == 'audi')\nprint(car != 'audi')\nprint(car == 'subaru' or car == 'audi')\nprint(car == 'bmw')\nprint('subaru' in ['subaru'])\nprint('bmw' in ['subaru'])\nprint(car.title() == 'Subaru')\nprint(len(car) > 3)\nprint(car.startswith('s'))\n", 'True\nFalse\nTrue\nTrue\nFalse\nTrue\nFalse\nTrue\nTrue\nTrue\n'),
    ("ch05/ex_5_2.py", "name = 'Ada'\nprint(name.lower() == 'ada')\nprint(name.lower() == 'bob')\nprint(5 > 3)\nprint(3 > 5)\nprint(5 >= 5)\nprint(2 <= 1)\nprint('a' in 'Ada')\nprint('z' in 'Ada')\nprint(name and True)\nprint(len(name) == 3)\n", 'True\nFalse\nTrue\nFalse\nTrue\nFalse\nTrue\nFalse\nAda\nTrue\n'),
    ("ch05/ex_5_3.py", "alien_color = 'green'\nif alien_color == 'green':\n    print('5 points')\n", '5 points\n'),
    ("ch05/ex_5_4.py", "alien_color = 'yellow'\nif alien_color == 'green':\n    print('5')\nelse:\n    print('10')\n", '10\n'),
    ("ch05/ex_5_5.py", "alien_color = 'red'\nif alien_color == 'green':\n    print('5')\nelif alien_color == 'yellow':\n    print('10')\nelse:\n    print('15')\n", '15\n'),
    ("ch05/ex_5_6.py", "age = 12\nif age < 2:\n    print('baby')\nelif age < 4:\n    print('toddler')\nelif age < 13:\n    print('kid')\nelse:\n    print('adult')\n", 'kid\n'),
    ("ch05/ex_5_7.py", "fruits = ['apple', 'banana']\nif 'apple' in fruits:\n    print('Apple found')\nif 'mango' not in fruits:\n    print('No mango')\nprint('done')\n", 'Apple found\nNo mango\ndone\n'),
    ("ch05/ex_5_8.py", "users = ['admin', 'ada', 'bob']\nfor user in users:\n    if user == 'admin':\n        print('Hello admin')\n    else:\n        print(f'Hello {user}')\n", 'Hello admin\nHello ada\nHello bob\n'),
    ("ch05/ex_5_9.py", "users = []\nif users:\n    print('hi')\nelse:\n    print('We need users!')\n", 'We need users!\n'),
    ("ch05/ex_5_10.py", "name = 'john'\nif name == 'john':\n    print('change username')\nelse:\n    print('available')\n", 'change username\n'),
    ("ch05/ex_5_11.py", "for n in range(1, 10):\n    if n == 1:\n        print('1st')\n    elif n == 2:\n        print('2nd')\n    else:\n        print(f'{n}th')\n", '1st\n2nd\n3th\n4th\n5th\n6th\n7th\n8th\n9th\n'),
    ("ch05/ex_5_12.py", "age = 18\nif age >= 18:\n    print('adult')\n", 'adult\n'),
    ("ch05/ex_5_13.py", "# Ideas: build a quiz app and a data explorer.\nprint('ideas recorded')\n", 'ideas recorded\n'),
]


def _load(path: str):
    full = BACKEND_ROOT / "graders" / path
    spec = importlib.util.spec_from_file_location(full.stem, full)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_ch03_through_ch05_graders_pass_samples() -> None:
    for path, code, stdout in SAMPLES:
        grader = _load(path)
        result = grader.grade(stdout, "", code)
        assert result["passed"] is True, f"{path} should pass: {result}"


def test_ch03_through_ch05_graders_fail_empty_code() -> None:
    for path, _, _ in SAMPLES:
        grader = _load(path)
        result = grader.grade("", "", "")
        assert result["passed"] is False, f"{path} should fail empty code"

