import importlib.util
from pathlib import Path

BACKEND_ROOT = Path(__file__).resolve().parents[2]

GRADERS = [
    ("ex_2_1", 'message = "Hi"\nprint(message)', "Hi\n"),
    ("ex_2_2", 'print("a")\nprint("b")', "a\nb\n"),
    ("ex_2_3", 'name = "Ada"\nprint(f"Hello, {name}")', "Hello, Ada\n"),
    ("ex_2_4", 'name="ada"\nprint(name.lower())\nprint(name.upper())\nprint(name.title())', "ada\nADA\nAda\n"),
    ("ex_2_5", 'print(\'Einstein said "Imagination is important."\')', 'Einstein said "Imagination is important."\n'),
    ("ex_2_6", 'print("Line1\\nLine2")', "Line1\nLine2\n"),
    ("ex_2_7", 'n="  ada  "\nprint(n.strip())\nprint(n.lstrip())\nprint(n.rstrip())', "ada\nada\nada\n"),
    ("ex_2_8", "print(8 + 8)", "16\n"),
    ("ex_2_9", 'n = 7\nprint(f"My favorite number is {n}")', "My favorite number is 7\n"),
    ("ex_2_10", "# greet user\nprint('hi')", "hi\n"),
    ("ex_2_11", "import this\n", "The Zen of Python\n"),
]


def _load(name: str):
    path = BACKEND_ROOT / "graders" / "ch02" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_ch02_graders_pass_correct_solutions() -> None:
    for name, code, stdout in GRADERS:
        grader = _load(name)
        result = grader.grade(stdout, "", code)
        assert result["passed"] is True, f"{name} should pass: {result}"


def test_ch02_graders_fail_empty_code() -> None:
    for name, _, _ in GRADERS:
        grader = _load(name)
        result = grader.grade("", "", "")
        assert result["passed"] is False, f"{name} should fail on empty code"