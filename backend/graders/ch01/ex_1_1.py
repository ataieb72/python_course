"""Exercise 1-1: python.org — research exercise; any runnable code passes."""


def grade(stdout: str, stderr: str, code: str) -> dict:
    if stderr.strip():
        return {
            "passed": False,
            "feedback": f"Your program raised an error:\n{stderr.strip()}",
        }
    return {
        "passed": True,
        "feedback": "Great! You ran Python code successfully. (Visit python.org to complete the research step.)",
    }