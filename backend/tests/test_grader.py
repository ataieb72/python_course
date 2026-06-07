import sys
from pathlib import Path

import pytest

from app.schemas.content import GraderRef
from app.services.grader import (
    apply_grader,
    grade_module,
    grade_output_contains,
    grade_output_equals,
    grade_output_regex,
)

FIXTURES = Path(__file__).resolve().parent / "fixtures"


def test_grade_output_equals_passes() -> None:
    outcome = grade_output_equals("Hello\n", "Hello\n")

    assert outcome.passed is True
    assert "Correct" in outcome.feedback


def test_grade_output_equals_fails_with_diff() -> None:
    outcome = grade_output_equals("Hi\n", "Hello\n")

    assert outcome.passed is False
    assert outcome.expected == "Hello"
    assert outcome.actual == "Hi"
    assert "Expected" in outcome.feedback


def test_grade_output_contains_passes() -> None:
    outcome = grade_output_contains("Hello Python world!\n", ["Hello", "Python"])

    assert outcome.passed is True


def test_grade_output_regex_passes() -> None:
    outcome = grade_output_regex("The answer is 16\n", r"\b16\b")

    assert outcome.passed is True


def test_grade_module_grader_loads_and_runs() -> None:
    outcome = grade_module(
        "hello\n",
        "",
        'message = "hello"\nprint(message)',
        "graders/ch02/ex_2_1.py",
    )

    assert outcome.passed is True


def test_grade_module_exception_returns_safe_error(monkeypatch: pytest.MonkeyPatch) -> None:
    def boom(*_args, **_kwargs):
        raise RuntimeError("secret internals")

    monkeypatch.setattr("app.services.grader._load_module_grader", boom)
    outcome = grade_module("", "", "", "graders/ch02/ex_2_1.py")

    assert outcome.passed is False
    assert "secret internals" not in outcome.feedback


def test_apply_grader_output_equals_via_ref() -> None:
    grader = GraderRef(type="output_equals", expected="4")
    outcome = apply_grader(grader, "4\n", "", "print(2+2)")

    assert outcome.passed is True