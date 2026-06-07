import importlib.util
import sys
from pathlib import Path

BACKEND_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BACKEND_ROOT))
from app.services.executor import PythonExecutor

SAMPLES = [
    ("ch09/ex_9_1.py", "class Restaurant:\n    def __init__(self, name, cuisine):\n        self.restaurant_name = name\n        self.cuisine_type = cuisine\n    def describe_restaurant(self):\n        print(self.restaurant_name, self.cuisine_type)\n    def open_restaurant(self):\n        print('Open')\nr = Restaurant('The Place', 'Italian')\nprint(r.restaurant_name)\nprint(r.cuisine_type)\nr.describe_restaurant()\nr.open_restaurant()\n", 'The Place\nItalian\nThe Place Italian\nOpen\n'),
    ("ch09/ex_9_2.py", "class Restaurant:\n    def __init__(self, name, cuisine):\n        self.restaurant_name = name\n        self.cuisine_type = cuisine\n    def describe_restaurant(self):\n        print(self.restaurant_name, self.cuisine_type)\nfor args in [('A', 'x'), ('B', 'y'), ('C', 'z')]:\n    Restaurant(*args).describe_restaurant()\n", 'A x\nB y\nC z\n'),
    ("ch09/ex_9_3.py", "class User:\n    def __init__(self, first, last, location):\n        self.first_name = first\n        self.last_name = last\n        self.location = location\n    def describe_user(self):\n        print(self.first_name, self.last_name, self.location)\n    def greet_user(self):\n        print(f'Hi {self.first_name}')\nfor u in [User('Ada', 'L', 'London'), User('Bob', 'S', 'NYC')]:\n    u.describe_user()\n    u.greet_user()\n", 'Ada L London\nHi Ada\nBob S NYC\nHi Bob\n'),
    ("ch09/ex_9_4.py", "class Restaurant:\n    def __init__(self, name, cuisine):\n        self.restaurant_name = name\n        self.cuisine_type = cuisine\n        self.number_served = 0\n    def set_number_served(self, n):\n        self.number_served = n\n    def increment_number_served(self, n):\n        self.number_served += n\nr = Restaurant('Cafe', 'French')\nprint(r.number_served)\nr.set_number_served(100)\nprint(r.number_served)\nr.increment_number_served(12)\nprint(r.number_served)\n", '0\n100\n112\n'),
    ("ch09/ex_9_5.py", "class User:\n    def __init__(self, name):\n        self.name = name\n        self.login_attempts = 0\n    def increment_login_attempts(self):\n        self.login_attempts += 1\n    def reset_login_attempts(self):\n        self.login_attempts = 0\nu = User('ada')\nu.increment_login_attempts()\nu.increment_login_attempts()\nprint(u.login_attempts)\nu.reset_login_attempts()\nprint(u.login_attempts)\n", '2\n0\n'),
    ("ch09/ex_9_6.py", "class Restaurant:\n    def __init__(self, name, cuisine):\n        self.restaurant_name = name\n        self.cuisine_type = cuisine\nclass IceCreamStand(Restaurant):\n    def __init__(self, name, cuisine):\n        super().__init__(name, cuisine)\n        self.flavors = ['vanilla', 'chocolate']\n    def show_flavors(self):\n        print(self.flavors)\nIceCreamStand('Sweet', 'dessert').show_flavors()\n", "['vanilla', 'chocolate']\n"),
    ("ch09/ex_9_7.py", "class User:\n    def __init__(self, name):\n        self.name = name\nclass Admin(User):\n    def __init__(self, name):\n        super().__init__(name)\n        self.privileges = ['can add post', 'can delete post']\n    def show_privileges(self):\n        print(self.privileges)\nAdmin('ada').show_privileges()\n", "['can add post', 'can delete post']\n"),
    ("ch09/ex_9_8.py", "class Privileges:\n    def __init__(self, privileges):\n        self.privileges = privileges\n    def show_privileges(self):\n        print(self.privileges)\nclass Admin:\n    def __init__(self):\n        self.privileges = Privileges(['can ban user'])\n    def show_privileges(self):\n        self.privileges.show_privileges()\nAdmin().show_privileges()\n", "['can ban user']\n"),
    ("ch09/ex_9_9.py", 'class Battery:\n    def __init__(self, size=40):\n        self.battery_size = size\n    def upgrade_battery(self):\n        if self.battery_size != 85:\n            self.battery_size = 85\n    def get_range(self):\n        print(self.battery_size)\nb = Battery()\nb.get_range()\nb.upgrade_battery()\nb.get_range()\n', '40\n85\n'),
    ("ch09/ex_9_10.py", "with open('restaurant.py', 'w') as f:\n    f.write('''class Restaurant:\\n    def __init__(self, name, cuisine):\\n        self.restaurant_name = name\\n        self.cuisine_type = cuisine\\n    def describe_restaurant(self):\\n        print(self.restaurant_name)\\n''')\nfrom restaurant import Restaurant\nRestaurant('Cafe', 'Thai').describe_restaurant()\n", 'Cafe\n'),
    ("ch09/ex_9_11.py", 'with open(\'admin.py\', \'w\') as f:\n    f.write(\'\'\'class User:\\n    def __init__(self, name):\\n        self.name = name\\nclass Privileges:\\n    def __init__(self, items):\\n        self.privileges = items\\n    def show_privileges(self):\\n        print(self.privileges)\\nclass Admin(User):\\n    def __init__(self, name):\\n        super().__init__(name)\\n        self.privileges = Privileges(["can edit"])\\n    def show_privileges(self):\\n        self.privileges.show_privileges()\\n\'\'\')\nfrom admin import Admin\nAdmin(\'ada\').show_privileges()\n', "['can edit']\n"),
    ("ch09/ex_9_12.py", 'with open(\'user.py\', \'w\') as f:\n    f.write(\'class User:\\n    def __init__(self, name):\\n        self.name = name\\n\')\nwith open(\'privileges.py\', \'w\') as f:\n    f.write(\'\'\'class Privileges:\\n    def show_privileges(self):\\n        print("ok")\\n\'\'\')\nwith open(\'admin.py\', \'w\') as f:\n    f.write(\'\'\'from user import User\\nfrom privileges import Privileges\\nclass Admin(User):\\n    def show_privileges(self):\\n        Privileges().show_privileges()\\n\'\'\')\nfrom admin import Admin\nAdmin(\'ada\').show_privileges()\n', 'ok\n'),
    ("ch09/ex_9_13.py", "from collections import OrderedDict\nglossary = OrderedDict()\nfor pair in [('if', 'a'), ('list', 'b')]:\n    glossary[pair[0]] = pair[1]\nfor term, meaning in glossary.items():\n    print(term, meaning)\n", 'if a\nlist b\n'),
    ("ch09/ex_9_14.py", 'from random import randint\nclass Die:\n    def __init__(self, sides=6):\n        self.sides = sides\n    def roll_die(self):\n        print(randint(1, self.sides))\nd6 = Die()\nfor _ in range(3):\n    d6.roll_die()\n', '1\n'),
    ("ch09/ex_9_15.py", "# Explored collections.OrderedDict and random.randint.\nimport collections\nprint('explored')\n", 'explored\n'),
    ("ch10/ex_10_1.py", "lines = ['In Python you can print.\\n', 'In Python you can loop.\\n']\nwith open('learning_python.txt', 'w') as f:\n    f.writelines(lines)\nwith open('learning_python.txt') as f:\n    print(f.read(), end='')\nwith open('learning_python.txt') as f:\n    for line in f:\n        print(line, end='')\nwith open('learning_python.txt') as f:\n    stored = f.readlines()\nfor line in stored:\n    print(line, end='')\n", 'In Python you can print.\nIn Python you can loop.\nIn Python you can print.\nIn Python you can loop.\nIn Python you can print.\nIn Python you can loop.\n'),
    ("ch10/ex_10_2.py", "with open('learning_python.txt', 'w') as f:\n    f.write('I love Python.\\n')\nwith open('learning_python.txt') as f:\n    for line in f:\n        print(line.replace('Python', 'C'), end='')\n", 'I love C.\n'),
    ("ch10/ex_10_8.py", "files = ['cats.txt', 'dogs.txt']\nfor name in files:\n    with open(name, 'w') as f:\n        f.write('willie\\nmimi\\n')\nfor name in files:\n    try:\n        with open(name) as f:\n            print(f.read(), end='')\n    except FileNotFoundError:\n        print(f'Missing {name}')\n", 'willie\nmimi\nwillie\nmimi\n'),
    ("ch10/ex_10_9.py", "for name in ['cats.txt', 'dogs.txt']:\n    try:\n        with open(name) as f:\n            print(f.read(), end='')\n    except FileNotFoundError:\n        pass\n", ''),
    ("ch10/ex_10_10.py", "text = 'The cat sat on the mat with the other animals.'\nwith open('sample.txt', 'w') as f:\n    f.write(text)\nwith open('sample.txt') as f:\n    content = f.read()\nprint(content.lower().count('the'))\n", '2\n'),
    ("ch11/ex_11_1.py", "def city_country(city, country):\n    return f'{city.title()}, {country.title()}'\n\nimport unittest\n\nclass CityCountryTest(unittest.TestCase):\n    def test_city_country(self):\n        self.assertEqual(city_country('santiago', 'chile'), 'Santiago, Chile')\n\nunittest.main()\n", ''),
    ("ch11/ex_11_2.py", "def city_country(city, country, population=None):\n    result = f'{city.title()}, {country.title()}'\n    if population:\n        result += f' - population {population}'\n    return result\n\nimport unittest\n\nclass CityCountryTest(unittest.TestCase):\n    def test_city_country(self):\n        self.assertEqual(city_country('santiago', 'chile'), 'Santiago, Chile')\n    def test_city_country_population(self):\n        got = city_country('santiago', 'chile', population=5_000_000)\n        self.assertEqual(got, 'Santiago, Chile - population 5000000')\n\nunittest.main()\n", ''),
    ("ch11/ex_11_3.py", "class Employee:\n    def __init__(self, first, last, salary):\n        self.first = first\n        self.last = last\n        self.salary = salary\n    def give_raise(self, amount=5000):\n        self.salary += amount\n\nimport unittest\n\nclass EmployeeTest(unittest.TestCase):\n    def setUp(self):\n        self.employee = Employee('ada', 'lovelace', 50_000)\n    def test_give_default_raise(self):\n        self.employee.give_raise()\n        self.assertEqual(self.employee.salary, 55_000)\n    def test_give_custom_raise(self):\n        self.employee.give_raise(10_000)\n        self.assertEqual(self.employee.salary, 60_000)\n\nunittest.main()\n", ''),
]

INPUT_SAMPLES = [
    ("ch10/ex_10_3.py", "name = input('Name? ')\nwith open('guest.txt', 'w') as f:\n    f.write(name)\nprint('saved')\n", 'Ada\n', 'Name? saved\n'),
    ("ch10/ex_10_4.py", "while True:\n    name = input('Name (quit to stop): ')\n    if name == 'quit':\n        break\n    with open('guest_book.txt', 'a') as f:\n        f.write(name + '\\n')\n    print(f'Hello, {name}!')\n", 'Alice\nquit\n', 'Name (quit to stop): Hello, Alice!\nName (quit to stop): '),
    ("ch10/ex_10_5.py", "while True:\n    reason = input('Why do you like programming? ')\n    if reason == 'quit':\n        break\n    with open('poll.txt', 'a') as f:\n        f.write(reason + '\\n')\n    print('Thanks!')\n", 'I love Python\nquit\n', 'Why do you like programming? Thanks!\nWhy do you like programming? '),
    ("ch10/ex_10_6.py", "try:\n    a = int(input('First: '))\n    b = int(input('Second: '))\n    print(a + b)\nexcept ValueError:\n    print('Please enter numbers only.')\n", '5\n3\n', 'First: Second: 8\n'),
    ("ch10/ex_10_7.py", "while True:\n    first = input('First number (q to quit): ')\n    if first == 'q':\n        break\n    second = input('Second number: ')\n    try:\n        print(int(first) + int(second))\n    except ValueError:\n        print('Please use numbers.')\n", '10\n5\nq\n', 'First number (q to quit): Second number: 15\nFirst number (q to quit): '),
    ("ch10/ex_10_11.py", "import json\nnumber = int(input('Favorite number? '))\nwith open('number.json', 'w') as f:\n    json.dump(number, f)\nprint('saved')\n", '42\n', 'Favorite number? saved\n'),
    ("ch10/ex_10_12.py", "import json\nfrom pathlib import Path\npath = Path('number.json')\nif path.exists():\n    with path.open() as f:\n        number = json.load(f)\n    print(f'I know your favorite number! It is {number}.')\nelse:\n    number = int(input('Favorite number? '))\n    with path.open('w') as f:\n        json.dump(number, f)\n    print('saved')\n", '7\n', 'Favorite number? saved\n'),
    ("ch10/ex_10_13.py", "import json\nusername = 'ada'\nwith open('username.json', 'w') as f:\n    json.dump(username, f)\nwith open('username.json') as f:\n    stored = json.load(f)\nanswer = input(f'Is {stored} your username? ')\nif answer.lower() == 'yes':\n    print(f'Welcome back, {stored}!')\nelse:\n    new_name = input('Enter username: ')\n    with open('username.json', 'w') as f:\n        json.dump(new_name, f)\n    print(f'We will remember {new_name}.')\n", 'yes\n', 'Is ada your username? Welcome back, ada!\n'),
]

UNITTEST_SAMPLES = [
    ("ch11/ex_11_1.py", "def city_country(city, country):\n    return f'{city.title()}, {country.title()}'\n\nimport unittest\n\nclass CityCountryTest(unittest.TestCase):\n    def test_city_country(self):\n        self.assertEqual(city_country('santiago', 'chile'), 'Santiago, Chile')\n\nunittest.main()\n"),
    ("ch11/ex_11_2.py", "def city_country(city, country, population=None):\n    result = f'{city.title()}, {country.title()}'\n    if population:\n        result += f' - population {population}'\n    return result\n\nimport unittest\n\nclass CityCountryTest(unittest.TestCase):\n    def test_city_country(self):\n        self.assertEqual(city_country('santiago', 'chile'), 'Santiago, Chile')\n    def test_city_country_population(self):\n        got = city_country('santiago', 'chile', population=5_000_000)\n        self.assertEqual(got, 'Santiago, Chile - population 5000000')\n\nunittest.main()\n"),
    ("ch11/ex_11_3.py", "class Employee:\n    def __init__(self, first, last, salary):\n        self.first = first\n        self.last = last\n        self.salary = salary\n    def give_raise(self, amount=5000):\n        self.salary += amount\n\nimport unittest\n\nclass EmployeeTest(unittest.TestCase):\n    def setUp(self):\n        self.employee = Employee('ada', 'lovelace', 50_000)\n    def test_give_default_raise(self):\n        self.employee.give_raise()\n        self.assertEqual(self.employee.salary, 55_000)\n    def test_give_custom_raise(self):\n        self.employee.give_raise(10_000)\n        self.assertEqual(self.employee.salary, 60_000)\n\nunittest.main()\n"),
]


def _load(path: str):
    full = BACKEND_ROOT / "graders" / path
    spec = importlib.util.spec_from_file_location(full.stem, full)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_ch09_through_ch11_graders_pass_samples() -> None:
    for path, code, stdout in SAMPLES:
        grader = _load(path)
        result = grader.grade(stdout, "", code)
        assert result["passed"] is True, f"{path} should pass: {result}"


def test_ch09_through_ch11_graders_fail_empty_code() -> None:
    for path, _, _ in SAMPLES:
        grader = _load(path)
        result = grader.grade("", "", "")
        assert result["passed"] is False, f"{path} should fail empty code"


def test_ch10_input_exercises_grade_with_stdin() -> None:
    executor = PythonExecutor()
    for path, code, stdin, _expected in INPUT_SAMPLES:
        grader = _load(path)
        result = executor.execute(code, stdin)
        assert result.exit_code == 0, f"{path} execution failed: {result.stderr}"
        graded = grader.grade(result.stdout, result.stderr, code)
        assert graded["passed"] is True, f"{path} should pass with stdin: {graded}"


def test_ch11_unittest_exercises_run_tests() -> None:
    executor = PythonExecutor()
    for path, code in UNITTEST_SAMPLES:
        grader = _load(path)
        result = executor.execute(code)
        assert result.exit_code == 0, f"{path} execution failed: {result.stderr}"
        graded = grader.grade(result.stdout, result.stderr, code)
        assert graded["passed"] is True, f"{path} should pass unittest run: {graded}"
        assert "OK" in result.stdout or "OK" in result.stderr, f"{path} unittest output should report OK"


def test_all_part_i_grader_modules_exist() -> None:
    import json

    content_root = BACKEND_ROOT.parent / "content"
    course = json.loads((content_root / "course.json").read_text(encoding="utf-8"))
    missing = []
    for part in course["parts"]:
        for chapter in part["chapters"]:
            for entry in chapter.get("exercises", []):
                exercise = json.loads(
                    (content_root / "exercises" / f"{entry['id']}.json").read_text(encoding="utf-8")
                )
                grader_path = exercise["grader"].get("path")
                if not grader_path:
                    missing.append(entry["id"])
                    continue
                full = BACKEND_ROOT / grader_path
                if not full.exists():
                    missing.append(entry["id"])
    assert not missing, f"Missing grader modules for: {missing}"

