"""Exercise 11-2 grader."""
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from graders._util import unittest_grade

def grade(stdout: str, stderr: str, code: str) -> dict:
    return unittest_grade(
        stdout, stderr, code,
        required_all=('def city_country', 'unittest', 'TestCase'),
        test_methods=('test_city_country', 'test_city_country_population'),
        min_lines=0,
        fail_msg='Your solution does not meet the exercise requirements yet.',
    )
