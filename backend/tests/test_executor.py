import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

import pytest

from app.services.executor import PythonExecutor


@pytest.fixture
def executor() -> PythonExecutor:
    return PythonExecutor(timeout_sec=5, python_executable=sys.executable)


def test_execute_print_hello_returns_stdout(executor: PythonExecutor) -> None:
    result = executor.execute('print("hello")')

    assert "hello" in result.stdout
    assert result.exit_code == 0
    assert result.timed_out is False
    assert result.duration_ms >= 0


def test_execute_syntax_error_returns_stderr(executor: PythonExecutor) -> None:
    result = executor.execute("def broken(\n")

    assert result.stdout == ""
    assert "SyntaxError" in result.stderr
    assert result.exit_code == 1
    assert result.timed_out is False


def test_execute_infinite_loop_times_out() -> None:
    executor = PythonExecutor(timeout_sec=1, python_executable=sys.executable)
    result = executor.execute("while True:\n    pass\n")

    assert result.timed_out is True
    assert result.duration_ms >= 1000


def test_execute_cleanup_removes_temp_files(executor: PythonExecutor) -> None:
    paths: list[str] = []
    original_mkdtemp = tempfile.mkdtemp

    def track_mkdtemp(*args, **kwargs):
        path = original_mkdtemp(*args, **kwargs)
        paths.append(path)
        return path

    with patch("tempfile.mkdtemp", side_effect=track_mkdtemp):
        executor.execute('print("cleanup")')

    for path in paths:
        assert not Path(path).exists()


def test_execute_with_stdin_reads_input_lines(executor: PythonExecutor) -> None:
    code = 'name = input("Name? ")\nage = input("Age? ")\nprint(f"{name} is {age}")'
    stdin = "Alice\n30\n"
    result = executor.execute(code, stdin=stdin)

    assert result.exit_code == 0
    assert "Alice is 30" in result.stdout
    assert result.timed_out is False