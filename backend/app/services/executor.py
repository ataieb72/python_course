import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path

from app.config import settings


@dataclass(frozen=True)
class ExecutionResult:
    stdout: str
    stderr: str
    exit_code: int
    duration_ms: int
    timed_out: bool


class PythonExecutor:
    def __init__(
        self,
        timeout_sec: int | None = None,
        python_executable: str | None = None,
    ) -> None:
        self.timeout_sec = timeout_sec if timeout_sec is not None else settings.execution_timeout_sec
        self.python_executable = python_executable or settings.python_executable

    def execute(self, code: str, stdin: str = "") -> ExecutionResult:
        try:
            compile(code, "<user_code>", "exec")
        except SyntaxError as exc:
            line = exc.lineno or 1
            return ExecutionResult(
                stdout="",
                stderr=f'SyntaxError: {exc.msg}\n  File "<user_code>", line {line}\n',
                exit_code=1,
                duration_ms=0,
                timed_out=False,
            )

        start = time.perf_counter()

        with tempfile.TemporaryDirectory() as tmpdir:
            script_path = Path(tmpdir) / "user_code.py"
            script_path.write_text(code, encoding="utf-8")

            try:
                completed = subprocess.run(
                    [self.python_executable, str(script_path)],
                    input=stdin or None,
                    capture_output=True,
                    text=True,
                    timeout=self.timeout_sec,
                    cwd=tmpdir,
                )
                duration_ms = int((time.perf_counter() - start) * 1000)
                return ExecutionResult(
                    stdout=completed.stdout,
                    stderr=completed.stderr,
                    exit_code=completed.returncode,
                    duration_ms=duration_ms,
                    timed_out=False,
                )
            except subprocess.TimeoutExpired as exc:
                duration_ms = int((time.perf_counter() - start) * 1000)
                stdout = _decode_output(exc.stdout)
                stderr = _decode_output(exc.stderr)
                return ExecutionResult(
                    stdout=stdout,
                    stderr=stderr,
                    exit_code=-1,
                    duration_ms=duration_ms,
                    timed_out=True,
                )


def _decode_output(value: str | bytes | None) -> str:
    if value is None:
        return ""
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    return value