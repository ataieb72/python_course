"""Exercise 1-3: Infinite Skills — describe what you can create with Python."""


def grade(stdout: str, stderr: str, code: str) -> dict:
    if stderr.strip():
        return {
            "passed": False,
            "feedback": f"Your program raised an error:\n{stderr.strip()}",
        }
    if len(stdout.strip()) >= 10:
        return {
            "passed": True,
            "feedback": "Correct! You printed a message about what you can do with Python.",
        }
    return {
        "passed": False,
        "feedback": "Print a short message about something you want to create with Python.",
        "hint": "Use print() to describe a game, website, or app you would like to build.",
    }