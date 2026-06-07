import importlib.util
import sys
from pathlib import Path

BACKEND_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BACKEND_ROOT))
from app.services.executor import PythonExecutor

SAMPLES = [
    ("ch06/ex_6_1.py", "person = {'first_name': 'Ada', 'last_name': 'Lovelace', 'age': 36, 'city': 'London'}\nprint(person['first_name'])\nprint(person['last_name'])\nprint(person['age'])\n", 'Ada\nLovelace\n36\n'),
    ("ch06/ex_6_2.py", 'nums = {\'ada\': 7, \'bob\': 42}\nfor name, number in nums.items():\n    print(f"{name}: {number}")\n', 'ada: 7\nbob: 42\n'),
    ("ch06/ex_6_3.py", 'glossary = {\'variable\': \'A name for a value\', \'function\': \'A reusable block\', \'loop\': \'Repeated code\'}\nfor term, meaning in glossary.items():\n    print(f"{term}: {meaning}")\n', 'variable: A name for a value\nfunction: A reusable block\nloop: Repeated code\n'),
    ("ch06/ex_6_4.py", "glossary = {'if': 'a', 'list': 'b', 'tuple': 'c', 'dict': 'd', 'set': 'e'}\nfor term, meaning in glossary.items():\n    print(term, meaning)\n", 'if a\nlist b\ntuple c\ndict d\nset e\n'),
    ("ch06/ex_6_5.py", 'rivers = {\'nile\': \'egypt\', \'amazon\': \'brazil\', \'mississippi\': \'usa\'}\nfor river, country in rivers.items():\n    print(f"The {river.title()} runs through {country.title()}.")\n', 'The Nile runs through Egypt.\nThe Amazon runs through Brazil.\nThe Mississippi runs through Usa.\n'),
    ("ch06/ex_6_6.py", 'favorite_languages = {\'jen\': \'python\', \'sarah\': \'c\'}\npeople = [\'jen\', \'edward\']\nfor person in people:\n    if person in favorite_languages:\n        print(f"Thanks {person.title()} for responding.")\n    else:\n        print(f"{person.title()}, please take our poll!")\n', 'Thanks Jen for responding.\nEdward, please take our poll!\n'),
    ("ch06/ex_6_7.py", "people = [{'name': 'Ada', 'age': 36}, {'name': 'Bob', 'age': 25}]\nfor person in people:\n    print(person['name'], person['age'])\n", 'Ada 36\nBob 25\n'),
    ("ch06/ex_6_8.py", 'pets = {\'dog\': \'willie\', \'cat\': \'whiskers\', \'fish\': \'goldie\'}\nfor animal, name in pets.items():\n    print(f"{animal}: {name}")\n', 'dog: willie\ncat: whiskers\nfish: goldie\n'),
    ("ch06/ex_6_9.py", "places = {'ada': ['paris'], 'bob': ['tokyo', 'nyc']}\nfor person, favorites in places.items():\n    print(person, favorites)\n", "ada ['paris']\nbob ['tokyo', 'nyc']\n"),
    ("ch06/ex_6_10.py", "nums = {'ada': 7, 'bob': 42}\nfor name, number in nums.items():\n    print(name, number)\n", 'ada 7\nbob 42\n'),
    ("ch06/ex_6_11.py", "cities = {'france': ['paris'], 'japan': ['tokyo', 'osaka']}\nfor country, city_list in cities.items():\n    print(country, city_list)\n", "france ['paris']\njapan ['tokyo', 'osaka']\n"),
    ("ch06/ex_6_12.py", 'cities = {\'uk\': [\'london\', \'manchester\']}\nfor country, city_list in cities.items():\n    for city in city_list:\n        print(f"{city.title()} is in {country.title()}.")\n', 'London is in Uk.\nManchester is in Uk.\n'),
    ("ch07/ex_7_7.py", "while True:\n    print('running')\n    break\n", 'running\n'),
    ("ch07/ex_7_8.py", 'sandwiches = [\'tuna\', \'ham\']\nwhile sandwiches:\n    current = sandwiches.pop()\n    print(f"I made your {current} sandwich.")\nprint(\'No more sandwiches.\')\n', 'I made your ham sandwich.\nI made your tuna sandwich.\nNo more sandwiches.\n'),
    ("ch07/ex_7_9.py", 'orders = [\'pastrami\', \'tuna\', \'pastrami\', \'veggie\']\nwhile \'pastrami\' in orders:\n    orders.remove(\'pastrami\')\nwhile orders:\n    print(f"Making {orders.pop()} sandwich.")\n', 'Making veggie sandwich.\nMaking tuna sandwich.\n'),
    ("ch08/ex_8_1.py", "def display_message():\n    print('Learning functions!')\n\ndisplay_message()\n", 'Learning functions!\n'),
    ("ch08/ex_8_2.py", "def favorite_book(title):\n    print(f'One favorite is {title}.')\n\nfavorite_book('Alice')\n", 'One favorite is Alice.\n'),
    ("ch08/ex_8_3.py", "def make_shirt(size, message):\n    print(size, message)\n\nmake_shirt('L', 'Hi')\n", 'L Hi\n'),
    ("ch08/ex_8_4.py", "def make_shirt(size, message='I love Python'):\n    print(size, message)\nmake_shirt('M')\nmake_shirt('S', 'Hello')\n", 'M I love Python\nS Hello\n'),
    ("ch08/ex_8_5.py", "def describe_city(city, country='Iceland'):\n    print(f'{city} is in {country}.')\ndescribe_city('Reykjavik')\ndescribe_city('London', 'UK')\n", 'Reykjavik is in Iceland.\nLondon is in UK.\n'),
    ("ch08/ex_8_6.py", "def city_country(city, country):\n    return f'{city}, {country}'\nprint(city_country('santiago', 'chile'))\n", 'santiago, chile\n'),
    ("ch08/ex_8_7.py", "def make_album(artist, title, tracks=None):\n    album = {'artist': artist, 'title': title}\n    if tracks:\n        album['tracks'] = tracks\n    return album\nprint(make_album('a', 'b'))\nprint(make_album('c', 'd', 9))\n", "{'artist': 'a', 'title': 'b'}\n{'artist': 'c', 'title': 'd', 'tracks': 9}\n"),
    ("ch08/ex_8_9.py", "def show_magicians(names):\n    for name in names:\n        print(name)\nshow_magicians(['ada', 'bob'])\n", 'ada\nbob\n'),
    ("ch08/ex_8_10.py", "def make_great(names):\n    for i, name in enumerate(names):\n        names[i] = name + ' the Great'\nmagicians = ['ada']\nmake_great(magicians)\n", ''),
    ("ch08/ex_8_11.py", "def make_great(names):\n    return [n + ' the Great' for n in names]\noriginal = ['ada']\ncopy = original[:]\ngreat = make_great(copy)\nprint(original)\nprint(great)\n", "['ada']\n['ada the Great']\n"),
    ("ch08/ex_8_12.py", "def make_sandwich(*items):\n    print('Making sandwich with:', items)\nmake_sandwich('tuna', 'lettuce')\n", "Making sandwich with: ('tuna', 'lettuce')\n"),
    ("ch08/ex_8_13.py", "def build_profile(first, last, **info):\n    profile = {'first': first, 'last': last}\n    profile.update(info)\n    return profile\nprint(build_profile('ada', 'lovelace', location='london'))\n", "{'first': 'ada', 'last': 'lovelace', 'location': 'london'}\n"),
    ("ch08/ex_8_14.py", "def make_car(manufacturer, model, **options):\n    car = {'manufacturer': manufacturer, 'model': model}\n    car.update(options)\n    return car\nprint(make_car('subaru', 'outback', color='blue'))\n", "{'manufacturer': 'subaru', 'model': 'outback', 'color': 'blue'}\n"),
    ("ch08/ex_8_15.py", "designs = ['phone case', 'statue']\ncompleted = []\nwhile designs:\n    current = designs.pop()\n    print(f'Printing {current}')\n    completed.append(current)\n", 'Printing statue\nPrinting phone case\n'),
    ("ch08/ex_8_16.py", '# would import pizza module in full project\nimport math\nprint(math.sqrt(16))\n', '4.0\n'),
    ("ch08/ex_8_17.py", "def greet(name):\n    print(f'Hello, {name}!')\n\ngreet('Ada')\n", 'Hello, Ada!\n'),
]

INPUT_SAMPLES = [
    ("ch07/ex_7_1.py", 'car = input("What car? ")\nprint(f"Let me find you a {car}.")\n', 'Subaru\n', 'What car? Let me find you a Subaru.\n'),
    ("ch07/ex_7_2.py", 'people = int(input("How many people? "))\nif people > 8:\n    print("You will have to wait.")\nelse:\n    print("Your table is ready.")\n', '8\n', 'How many people? Your table is ready.\n'),
    ("ch07/ex_7_3.py", 'number = int(input("Enter a number: "))\nprint(number % 10 == 0)\n', '10\n', 'Enter a number: True\n'),
    ("ch07/ex_7_4.py", 'prompt = "Enter topping (quit to finish): "\nwhile True:\n    topping = input(prompt)\n    if topping == "quit":\n        break\n    print(f"I will add {topping} to your pizza.")\n', 'pepperoni\nmushrooms\nquit\n', 'Enter topping (quit to finish): I will add pepperoni to your pizza.\nEnter topping (quit to finish): I will add mushrooms to your pizza.\nEnter topping (quit to finish): '),
    ("ch07/ex_7_5.py", 'prompt = "Enter your age (quit to stop): "\nwhile True:\n    age = input(prompt)\n    if age == "quit":\n        break\n    age = int(age)\n    if age < 3:\n        print("Your ticket is free.")\n    elif age < 12:\n        print("Your ticket is $10.")\n    else:\n        print("Your ticket is $15.")\n', '12\n3\nquit\n', 'Enter your age (quit to stop): Your ticket is $15.\nEnter your age (quit to stop): Your ticket is free.\nEnter your age (quit to stop): '),
    ("ch07/ex_7_6.py", 'prompt = "Enter yes, no, or quit: "\nwhile True:\n    answer = input(prompt)\n    if answer == "quit":\n        break\n    print(f"You entered {answer}.")\n', 'yes\nno\nquit\n', 'Enter yes, no, or quit: You entered yes.\nEnter yes, no, or quit: You entered no.\nEnter yes, no, or quit: '),
    ("ch07/ex_7_10.py", 'while True:\n    place = input("Dream vacation? ")\n    if place == "quit":\n        break\n    print(f"You would like to visit {place}.")\n', 'Hawaii\nquit\n', 'Dream vacation? You would like to visit Hawaii.\nDream vacation? '),
    ("ch08/ex_8_8.py", 'def make_album(artist, title, tracks=None):\n    album = {"artist": artist, "title": title}\n    if tracks:\n        album["tracks"] = tracks\n    return album\nwhile True:\n    artist = input("Artist name (quit to stop): ")\n    if artist == "quit":\n        break\n    title = input("Album title: ")\n    print(make_album(artist, title))\n', 'The Beatles\nAbbey Road\nquit\n', "Artist name (quit to stop): Album title: {'artist': 'The Beatles', 'title': 'Abbey Road'}\nArtist name (quit to stop): "),
]


def _load(path: str):
    full = BACKEND_ROOT / "graders" / path
    spec = importlib.util.spec_from_file_location(full.stem, full)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_ch06_through_ch08_graders_pass_samples() -> None:
    for path, code, stdout in SAMPLES:
        grader = _load(path)
        result = grader.grade(stdout, "", code)
        assert result["passed"] is True, f"{path} should pass: {result}"


def test_ch06_through_ch08_graders_fail_empty_code() -> None:
    for path, _, _ in SAMPLES:
        grader = _load(path)
        result = grader.grade("", "", "")
        assert result["passed"] is False, f"{path} should fail empty code"


def test_input_exercises_grade_with_stdin() -> None:
    executor = PythonExecutor()
    for path, code, stdin, _expected in INPUT_SAMPLES:
        grader = _load(path)
        result = executor.execute(code, stdin)
        assert result.exit_code == 0, f"{path} execution failed: {result.stderr}"
        graded = grader.grade(result.stdout, result.stderr, code)
        assert graded["passed"] is True, f"{path} should pass with stdin: {graded}"


def test_input_exercises_use_configured_stdin_lines() -> None:
    import json
    import sys

    sys.path.insert(0, str(BACKEND_ROOT.parent / "scripts"))
    import extract_pdf

    content_root = BACKEND_ROOT.parent / "content" / "exercises"
    for exercise_id, stdin_lines in extract_pdf.INPUT_EXERCISES.items():
        data = json.loads((content_root / f"{exercise_id}.json").read_text(encoding="utf-8"))
        assert data["requires_input"] is True
        assert data["stdin_lines"] == stdin_lines

