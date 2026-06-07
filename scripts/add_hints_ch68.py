"""Add level-1 hints to Chapter 6–8 exercise JSON files."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HINTS: dict[str, str] = {
    "6-1": "person = {'first_name': 'Ada', 'last_name': 'Lovelace', 'age': 36}",
    "6-2": "favorite_numbers = {'ada': 7, 'bob': 42}; print each value in a loop.",
    "6-3": "glossary = {'variable': 'A name for a value', ...}",
    "6-4": "Add five more terms to your glossary dictionary.",
    "6-5": "rivers = {'nile': 'egypt', 'amazon': 'brazil'}",
    "6-6": "Loop through names; check if each name is a key in favorite_languages.",
    "6-7": "people = [{'name': 'Ada'}, {'name': 'Bob'}]",
    "6-8": "pets = {'dog': 'willie', 'cat': 'whiskers'}",
    "6-9": "favorite_places = {'ada': ['paris'], 'bob': ['tokyo', 'nyc']}",
    "6-10": "Use items() to loop through names and favorite numbers.",
    "6-11": "cities = {'country': ['city1', 'city2']}",
    "6-12": "Use items() and a nested loop to print each city.",
    "7-1": 'car = input("What car? ")\nprint(f"Let me find you a {car}.")',
    "7-2": 'party = int(input("How many people? "))',
    "7-3": 'number = int(input("Enter a number: "))\nprint(number % 10 == 0)',
    "7-4": 'topping = input("Topping (quit to end): ")\nwhile topping != "quit": ...',
    "7-5": 'age = int(input("Age (enter quit to stop): "))',
    "7-6": 'answer = input("Continue? yes/no/quit: ")',
    "7-7": "while True:\n    print('running')  # press Ctrl+C to stop",
    "7-8": 'sandwich_orders = ["tuna", "pastrami"]\nwhile sandwich_orders: ...',
    "7-9": 'while "pastrami" in sandwich_orders: sandwich_orders.remove("pastrami")',
    "7-10": 'place = input("Dream vacation? ")\nwhile place != "quit": ...',
    "8-1": "def display_message():\n    print('Learning functions!')",
    "8-2": "def favorite_book(title):\n    print(f'One favorite is {title}.')",
    "8-3": "def make_shirt(size, message):\n    print(size, message)",
    "8-4": "def make_shirt(size, message='I love Python'):\n    ...",
    "8-5": "def describe_city(city, country='Iceland'):\n    print(f'{city} is in {country}.')",
    "8-6": "def city_country(city, country):\n    return f'{city}, {country}'",
    "8-7": "def make_album(artist, title, tracks=None):\n    ...",
    "8-8": "while True:\n    artist = input('Artist (quit to stop): ')",
    "8-9": "def show_magicians(magicians):\n    for name in magicians: print(name)",
    "8-10": "def make_great(magicians):\n    for i, name in enumerate(magicians): ...",
    "8-11": "great_magicians = make_great(magicians[:])  # use a copy",
    "8-12": "def make_sandwich(*items):\n    print(items)",
    "8-13": "build_profile('ada', 'lovelace', location='london')",
    "8-14": "def make_car(manufacturer, model, **options):\n    ...",
    "8-15": "Use a list of dicts and a while loop to simulate 3D printing.",
    "8-16": "import pizza\npizza.make_pizza(16, 'pepperoni')",
    "8-17": "Follow PEP 8 spacing inside function definitions.",
}

for exercise_id, hint in HINTS.items():
    path = ROOT / "content" / "exercises" / f"{exercise_id}.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["hints"] = [hint]
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"updated {exercise_id}")