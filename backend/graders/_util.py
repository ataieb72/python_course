"""Shared helpers for exercise grader modules."""


def basic_grade(
    stdout: str,
    stderr: str,
    code: str,
    *,
    required_all: tuple[str, ...] = (),
    required_any: tuple[str, ...] = (),
    min_lines: int = 1,
    pass_msg: str = "Correct!",
    fail_msg: str = "Your solution does not meet the exercise requirements yet.",
    hint: str | None = None,
    allow_stderr: bool = False,
) -> dict:
    if stderr.strip() and not allow_stderr:
        return {"passed": False, "feedback": f"Error:\n{stderr.strip()}"}

    missing = [part for part in required_all if part not in code]
    if missing:
        return {
            "passed": False,
            "feedback": fail_msg,
            "hint": hint,
        }

    if required_any and not any(part in code for part in required_any):
        return {
            "passed": False,
            "feedback": fail_msg,
            "hint": hint,
        }

    lines = [line for line in stdout.splitlines() if line.strip()]
    if min_lines and len(lines) < min_lines:
        return {
            "passed": False,
            "feedback": fail_msg if lines else "Your program should produce output.",
            "hint": hint,
            "actual": stdout.strip() or "(no output)",
        }

    return {"passed": True, "feedback": pass_msg}


def unittest_grade(
    stdout: str,
    stderr: str,
    code: str,
    *,
    required_all: tuple[str, ...] = (),
    required_any: tuple[str, ...] = (),
    test_methods: tuple[str, ...] = (),
    min_lines: int = 0,
    pass_msg: str = "Correct! Your unittest tests look good.",
    fail_msg: str = "Your solution does not meet the exercise requirements yet.",
    hint: str | None = None,
) -> dict:
    """Grade Chapter 11 exercises that use the unittest module."""
    combined = f"{stdout}\n{stderr}"
    if stderr.strip() and "Traceback" in stderr and "OK" not in combined:
        return {"passed": False, "feedback": f"Error:\n{stderr.strip()}"}

    missing = [part for part in required_all if part not in code]
    if missing:
        return {"passed": False, "feedback": fail_msg, "hint": hint}

    if required_any and not any(part in code for part in required_any):
        return {"passed": False, "feedback": fail_msg, "hint": hint}

    missing_tests = [name for name in test_methods if name not in code]
    if missing_tests:
        return {
            "passed": False,
            "feedback": f"Add test method(s): {', '.join(missing_tests)}.",
            "hint": hint,
        }

    ran_tests = "Ran " in combined and "test" in combined
    if ran_tests:
        if "FAILED" in combined or "ERROR" in combined or "FAIL:" in combined:
            return {
                "passed": False,
                "feedback": "Some tests failed. Fix your code and run unittest again.",
                "actual": combined.strip(),
            }
        if "OK" not in combined:
            return {
                "passed": False,
                "feedback": "Run unittest.main() and make sure all tests pass.",
                "actual": combined.strip() or "(no output)",
            }

    lines = [line for line in stdout.splitlines() if line.strip()]
    if min_lines and not ran_tests and len(lines) < min_lines:
        return {
            "passed": False,
            "feedback": fail_msg if lines else "Your program should produce output.",
            "hint": hint,
            "actual": stdout.strip() or "(no output)",
        }

    tests_run = len(test_methods) if test_methods else 1
    tests_passed = tests_run if ran_tests and "OK" in combined else (1 if not ran_tests else 0)
    return {
        "passed": True,
        "feedback": pass_msg,
        "tests_run": tests_run,
        "tests_passed": tests_passed if tests_passed else tests_run,
    }