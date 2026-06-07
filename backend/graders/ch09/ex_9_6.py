"""Exercise 9-6 grader."""
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from graders._util import basic_grade

def grade(stdout: str, stderr: str, code: str) -> dict:
    return basic_grade(
        stdout, stderr, code,
        required_all=('class IceCreamStand', 'flavors'),
        required_any=('Restaurant', 'describe_restaurant'),
        min_lines=1,
        fail_msg='Your solution does not meet the exercise requirements yet.',
    )
