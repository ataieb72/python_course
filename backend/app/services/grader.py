import importlib.util
import re
from dataclasses import dataclass
from pathlib import Path

from app.schemas.content import Exercise, GraderRef
from app.services.executor import ExecutionResult, PythonExecutor

BACKEND_ROOT = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class GraderOutcome:
    passed: bool
    feedback: str
    hint: str | None = None
    expected: str | None = None
    actual: str | None = None
    tests_run: int = 1
    tests_passed: int = 0


@dataclass(frozen=True)
class CheckOutcome:
    passed: bool
    stdout: str
    stderr: str
    exit_code: int
    duration_ms: int
    timed_out: bool
    feedback: str
    hint: str | None = None
    expected: str | None = None
    actual: str | None = None
    tests_run: int = 1
    tests_passed: int = 0


def normalize_output(text: str) -> str:
    lines = text.strip().splitlines()
    return "\n".join(line.rstrip() for line in lines)


def grade_output_equals(stdout: str, expected: str) -> GraderOutcome:
    actual = normalize_output(stdout)
    target = normalize_output(expected)
    if actual == target:
        return GraderOutcome(
            passed=True,
            feedback="Correct! Your output matches the expected result.",
            tests_passed=1,
        )
    return GraderOutcome(
        passed=False,
        feedback=f"Expected output to equal '{target}' but got '{actual}'.",
        expected=target,
        actual=actual,
        tests_passed=0,
    )


def grade_output_contains(stdout: str, substrings: list[str]) -> GraderOutcome:
    actual = stdout
    missing = [part for part in substrings if part not in actual]
    if not missing:
        return GraderOutcome(
            passed=True,
            feedback="Correct! Your output contains the required text.",
            tests_run=len(substrings),
            tests_passed=len(substrings),
        )
    return GraderOutcome(
        passed=False,
        feedback=f"Expected output to contain {missing!r}.",
        expected=", ".join(substrings),
        actual=actual.strip(),
        tests_run=len(substrings),
        tests_passed=len(substrings) - len(missing),
    )


def grade_output_regex(stdout: str, pattern: str) -> GraderOutcome:
    if re.search(pattern, stdout, re.MULTILINE):
        return GraderOutcome(
            passed=True,
            feedback="Correct! Your output matches the required pattern.",
            tests_passed=1,
        )
    return GraderOutcome(
        passed=False,
        feedback=f"Expected output to match pattern '{pattern}'.",
        expected=pattern,
        actual=stdout.strip(),
        tests_passed=0,
    )


def _load_module_grader(path: str):
    full_path = BACKEND_ROOT / path
    if not full_path.exists():
        raise FileNotFoundError(f"Grader module not found: {path}")
    module_name = f"grader_{full_path.stem}"
    spec = importlib.util.spec_from_file_location(module_name, full_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load grader module: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def grade_module(stdout: str, stderr: str, code: str, path: str) -> GraderOutcome:
    try:
        module = _load_module_grader(path)
        grade_fn = getattr(module, "grade", None)
        if grade_fn is None:
            return GraderOutcome(
                passed=False,
                feedback="Grader module is missing a grade() function.",
            )
        raw = grade_fn(stdout, stderr, code)
        return GraderOutcome(
            passed=bool(raw.get("passed")),
            feedback=str(raw.get("feedback", "")),
            hint=raw.get("hint"),
            expected=raw.get("expected"),
            actual=raw.get("actual"),
            tests_run=int(raw.get("tests_run", 1)),
            tests_passed=int(raw.get("tests_passed", 1 if raw.get("passed") else 0)),
        )
    except Exception:
        return GraderOutcome(
            passed=False,
            feedback="Grader encountered an error. Check your code and try again.",
        )


def apply_grader(
    grader: GraderRef,
    stdout: str,
    stderr: str,
    code: str,
) -> GraderOutcome:
    if grader.type == "output_equals":
        if not grader.expected:
            return GraderOutcome(passed=False, feedback="Grader misconfigured: missing expected output.")
        return grade_output_equals(stdout, grader.expected)
    if grader.type == "output_contains":
        if not grader.contains:
            return GraderOutcome(passed=False, feedback="Grader misconfigured: missing contains list.")
        return grade_output_contains(stdout, grader.contains)
    if grader.type == "output_regex":
        if not grader.pattern:
            return GraderOutcome(passed=False, feedback="Grader misconfigured: missing pattern.")
        return grade_output_regex(stdout, grader.pattern)
    if grader.type == "module":
        if not grader.path:
            return GraderOutcome(passed=False, feedback="Grader misconfigured: missing module path.")
        return grade_module(stdout, stderr, code, grader.path)
    return GraderOutcome(passed=False, feedback=f"Unknown grader type: {grader.type}")


class GradingService:
    def __init__(self, executor: PythonExecutor | None = None) -> None:
        self.executor = executor or PythonExecutor()

    def grade_exercise(self, exercise: Exercise, code: str, stdin: str = "") -> CheckOutcome:
        result = self.executor.execute(code, stdin=stdin)

        if result.timed_out:
            return CheckOutcome(
                passed=False,
                stdout=result.stdout,
                stderr=result.stderr,
                exit_code=result.exit_code,
                duration_ms=result.duration_ms,
                timed_out=True,
                feedback="Code exceeded the 5 second limit.",
                tests_passed=0,
            )

        if result.stderr and result.exit_code != 0 and "SyntaxError" in result.stderr:
            return CheckOutcome(
                passed=False,
                stdout=result.stdout,
                stderr=result.stderr,
                exit_code=result.exit_code,
                duration_ms=result.duration_ms,
                timed_out=False,
                feedback=f"Fix the syntax error before checking:\n{result.stderr.strip()}",
                actual=result.stderr.strip(),
                tests_passed=0,
            )

        grader_outcome = apply_grader(exercise.grader, result.stdout, result.stderr, code)

        return CheckOutcome(
            passed=grader_outcome.passed,
            stdout=result.stdout,
            stderr=result.stderr,
            exit_code=result.exit_code,
            duration_ms=result.duration_ms,
            timed_out=False,
            feedback=grader_outcome.feedback,
            hint=grader_outcome.hint,
            expected=grader_outcome.expected,
            actual=grader_outcome.actual,
            tests_run=grader_outcome.tests_run,
            tests_passed=grader_outcome.tests_passed,
        )