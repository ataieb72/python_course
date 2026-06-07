"""Exercise 3 11 grader."""
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from graders._util import basic_grade

def grade(stdout: str, stderr: str, code: str) -> dict:
    return basic_grade(
        stdout, stderr, code,
        required_all=('[', 'print'),
        min_lines=1,
        fail_msg='Use a list in your program and print something.',
    )
