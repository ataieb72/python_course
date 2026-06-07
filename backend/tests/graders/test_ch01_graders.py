import importlib.util
from pathlib import Path

BACKEND_ROOT = Path(__file__).resolve().parents[2]


def _load(path: str):
    full = BACKEND_ROOT / path
    spec = importlib.util.spec_from_file_location(full.stem, full)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_ex_1_1_grader_correct_solution() -> None:
    grader = _load("graders/ch01/ex_1_1.py")
    result = grader.grade("", "", "# visited python.org\n")
    assert result["passed"] is True


def test_ex_1_2_grader_typo_fails() -> None:
    grader = _load("graders/ch01/ex_1_2.py")
    fail = grader.grade("Hi\n", "", 'print("Hi")')
    assert fail["passed"] is False

    pass_result = grader.grade("Hello Python world!\n", "", 'print("Hello Python world!")')
    assert pass_result["passed"] is True


def test_ex_1_3_grader_passes_valid_output() -> None:
    grader = _load("graders/ch01/ex_1_3.py")
    result = grader.grade("I want to build games and websites with Python.\n", "", "print('...')")
    assert result["passed"] is True