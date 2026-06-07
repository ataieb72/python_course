"""Exercise 2-11: Zen of Python — import this and explore the Zen."""


def grade(stdout: str, stderr: str, code: str) -> dict:
    if stderr.strip() and "Zen" not in stdout:
        return {"passed": False, "feedback": f"Error:\n{stderr.strip()}"}
    if "import this" in code.replace(" ", "") or "Zen" in stdout or "Beautiful" in stdout:
        return {"passed": True, "feedback": "Correct! You imported this and saw the Zen of Python."}
    return {
        "passed": False,
        "feedback": "Run import this to display the Zen of Python.",
        "hint": "Type: import this",
    }