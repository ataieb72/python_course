"""Exercise 10-8 grader."""
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from graders._util import basic_grade

def grade(stdout: str, stderr: str, code: str) -> dict:
    return basic_grade(
        stdout, stderr, code,
        required_all=('try', 'except', 'open(', 'print'),
        required_any=('FileNotFoundError', 'FileNotFound'),
        min_lines=1,
        fail_msg='Your solution does not meet the exercise requirements yet.',
    )
