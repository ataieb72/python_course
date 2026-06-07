"""Live API spot-check for Ch 9-11 graders via /execute/check."""
from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request

BASE = "http://localhost:8000/api/v1"

CHECKS: list[tuple[str, str]] = [
    (
        "9-1",
        """class Restaurant:
    def __init__(self, name, cuisine):
        self.restaurant_name = name
        self.cuisine_type = cuisine
    def describe_restaurant(self):
        print(self.restaurant_name, self.cuisine_type)
    def open_restaurant(self):
        print('Open')
r = Restaurant('Cafe', 'Italian')
print(r.restaurant_name)
print(r.cuisine_type)
r.describe_restaurant()
r.open_restaurant()
""",
    ),
    (
        "10-8",
        """files = ['cats.txt', 'dogs.txt']
for name in files:
    with open(name, 'w') as f:
        f.write('willie\\nmimi\\n')
for name in files:
    try:
        with open(name) as f:
            print(f.read(), end='')
    except FileNotFoundError:
        print(f'Missing {name}')
""",
    ),
    (
        "10-6",
        """try:
    a = int(input('First: '))
    b = int(input('Second: '))
    print(a + b)
except ValueError:
    print('Please enter numbers only.')
""",
    ),
    (
        "11-2",
        """def city_country(city, country, population=None):
    result = f'{city.title()}, {country.title()}'
    if population:
        result += f' - population {population}'
    return result

import unittest

class CityCountryTest(unittest.TestCase):
    def test_city_country(self):
        self.assertEqual(city_country('santiago', 'chile'), 'Santiago, Chile')
    def test_city_country_population(self):
        got = city_country('santiago', 'chile', population=5_000_000)
        self.assertEqual(got, 'Santiago, Chile - population 5000000')

unittest.main()
""",
    ),
]


def post_check(exercise_id: str, code: str) -> dict:
    req = urllib.request.Request(
        f"{BASE}/execute/check",
        data=json.dumps({"exercise_id": exercise_id, "code": code}).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode())


def main() -> int:
    try:
        with urllib.request.urlopen(f"{BASE}/course", timeout=5) as resp:
            course = json.loads(resp.read().decode())
    except urllib.error.URLError as exc:
        print(f"Backend not reachable at {BASE}: {exc}")
        return 1

    part1 = course["parts"][0]
    exercise_count = sum(len(ch["exercises"]) for ch in part1["chapters"])
    print(f"Course loaded: {len(part1['chapters'])} chapters, {exercise_count} exercises")

    passed = 0
    for exercise_id, code in CHECKS:
        result = post_check(exercise_id, code)
        ok = result.get("passed")
        status = "PASS" if ok else "FAIL"
        feedback = str(result.get("feedback", ""))[:100]
        print(f"  {exercise_id}: {status} — {feedback}")
        if ok:
            passed += 1

    print(f"\nLive API spot-check: {passed}/{len(CHECKS)} passed")
    return 0 if passed == len(CHECKS) else 1


if __name__ == "__main__":
    raise SystemExit(main())