"""Add level-1 hints to Chapter 3–5 exercise JSON files."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HINTS: dict[str, str] = {
    "3-1": "names = ['Ada', 'Bob']; print(names[0]); print(names[1])",
    "3-2": "for name in names:\n    print(f'Hello, {name}!')",
    "3-3": "Create a list of your favorite things and print each item.",
    "3-4": "guests = ['Ada', 'Bob']; print(f'Please join us, {guests[0]}!')",
    "3-5": "Change one guest, then append() a new guest and print invitations.",
    "3-6": "Use insert() twice and append() once, then print each guest.",
    "3-7": "Use pop() in a loop, then del to clear the last two names.",
    "3-8": "Try sorted(), reverse(), sort(), and print the list after each change.",
    "3-9": "print(f'I am inviting {len(guests)} people.')",
    "3-10": "Use len(), sorted(), reverse(), sort(), and len() again.",
    "3-11": "Try accessing an invalid index, then fix it before finishing.",
    "4-1": "for pizza in pizzas:\n    print(f'I like {pizza} pizza.')",
    "4-2": "for animal in animals:\n    print(animal.title())",
    "4-3": "for number in range(1, 21):\n    print(number)",
    "4-4": "for value in range(1, 1_000_001):\n    print(value)  # use Ctrl+C after a few lines",
    "4-5": "print(min(numbers)) and print(max(numbers)) for a million-number range.",
    "4-6": "for n in range(1, 20, 2):\n    print(n)",
    "4-7": "for n in range(3, 31, 3):\n    print(n)",
    "4-8": "cubes = [n**3 for n in range(1, 11)]",
    "4-9": "print(cubes[:3]) to show the first three cubes.",
    "4-10": "print(items[:3]) and print(items[2:5])",
    "4-11": "friend_pizzas = my_pizzas[:] copies the list.",
    "4-12": "Use one for loop for foods and another for animals.",
    "4-13": "buffet = ('rice', 'beans'); for item in buffet: print(item)",
    "4-14": "Add a comment describing one PEP 8 guideline you follow.",
    "4-15": "Add comments explaining what each section of your code does.",
    "5-1": "print(car == 'subaru') and print(car == 'audi') to compare values.",
    "5-2": "Try tests with .lower(), in, and numeric comparisons.",
    "5-3": "if alien_color == 'green':\n    print('player earns 5 points')",
    "5-4": "Use if/else to print different point values.",
    "5-5": "Use if/elif/else for green, yellow, and red aliens.",
    "5-6": "Use if/elif chain checking different age ranges.",
    "5-7": "if 'apple' in favorite_fruits: print('Apple is a favorite!')",
    "5-8": "for user in users:\n    if user == 'admin': ...",
    "5-9": "if users: ... else: print('We need to find some users!')",
    "5-10": "if username in reserved: print('change your username')",
    "5-11": "Use if/elif to print 1st, 2nd, 3rd, etc.",
    "5-12": "Write readable spacing: if age >= 18: (not if age>=18:)",
    "5-13": "Use comments or print() to record project ideas.",
}

for exercise_id, hint in HINTS.items():
    path = ROOT / "content" / "exercises" / f"{exercise_id}.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["hints"] = [hint]
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"updated {exercise_id}")