"""Add level-1 hints to Chapter 9–11 exercise JSON files."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HINTS: dict[str, str] = {
    "9-1": "class Restaurant:\n    def __init__(self, name, cuisine_type): ...",
    "9-2": "restaurant = Restaurant('The Place', 'Italian')\nrestaurant.describe_restaurant()",
    "9-3": "class User:\n    def __init__(self, first, last, username): ...",
    "9-4": "my_car = Car('subaru', 'outback', 2019)\nprint(my_car.odometer_reading)",
    "9-5": "my_car.update_odometer(23)\nmy_car.increment_odometer()",
    "9-6": "class Battery:\n    def __init__(self, battery_size=75): ...",
    "9-7": "class Admin(User):\n    def __init__(self, ...):\n        super().__init__(...)",
    "9-8": "class IceCreamStand(Restaurant):\n    def __init__(self, name, flavors=[]): ...",
    "9-9": "from user import User\nfrom privileges import Admin",
    "9-10": "from restaurant import Restaurant",
    "9-11": "from user import User\nfrom admin import Admin",
    "9-12": "Store User, Privileges, and Admin in separate modules.",
    "9-13": "from user import User\nfrom admin import Admin",
    "9-14": "Store classes in modules and import only what you need.",
    "9-15": "Review import styles: import module, from module import Class.",
    "10-1": "with open('pi_digits.txt') as f:\n    print(f.read())",
    "10-2": "with open('learning_python.txt') as f:\n    for line in f: print(line.strip())",
    "10-3": "lines = open('learning_python.txt').readlines()",
    "10-4": "for line in lines:\n    print(line.replace('Python', 'C'))",
    "10-5": "with open('pi_million_digits.txt') as f:\n    contents = f.read()",
    "10-6": "try:\n    print(5/0)\nexcept ZeroDivisionError:\n    print('Cannot divide by zero')",
    "10-7": "while True:\n    try:\n        x = int(input('First: ')); y = int(input('Second: ')); print(x/y)",
    "10-8": "try:\n    open('missing.txt')\nexcept FileNotFoundError:\n    print('File not found.')",
    "10-9": "def count_words(path):\n    try: ... except FileNotFoundError: pass",
    "10-10": "import json\nnumbers = [2, 3, 5, 7, 11, 13]",
    "10-11": "username = input('Name? ')\nwith open('username.json', 'w') as f: json.dump(username, f)",
    "10-12": "try:\n    with open('username.json') as f: username = json.load(f)\nexcept FileNotFoundError: ...",
    "10-13": "Verify your remembered number appears in the first million digits of pi.",
    "11-1": "def city_country(city, country):\n    return f'{city.title()}, {country.title()}'",
    "11-2": "Add optional population parameter with default None.",
    "11-3": "class Employee:\n    def give_raise(self, amount=5000): ...",
}

for exercise_id, hint in HINTS.items():
    path = ROOT / "content" / "exercises" / f"{exercise_id}.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["hints"] = [hint]
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"updated {exercise_id}")