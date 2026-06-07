"""Exercise 11-3 grader."""
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from graders._util import unittest_grade

def grade(stdout: str, stderr: str, code: str) -> dict:
    return unittest_grade(
        stdout, stderr, code,
        required_all=('class Employee', 'def give_raise', 'unittest', 'TestCase'),
        required_any=('setUp', 'set_up'),
        test_methods=('test_give_default_raise', 'test_give_custom_raise'),
        min_lines=0,
        fail_msg='Your solution does not meet the exercise requirements yet.',
    )
