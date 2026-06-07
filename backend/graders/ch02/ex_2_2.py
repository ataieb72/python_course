"""Exercise 2-2: Simple Messages — print two messages."""


def grade(stdout: str, stderr: str, code: str) -> dict:
    if stderr.strip():
        return {"passed": False, "feedback": f"Error:\n{stderr.strip()}"}
    lines = [line for line in stdout.splitlines() if line.strip()]
    print_count = code.count("print")
    if len(lines) >= 2 or print_count >= 2:
        return {"passed": True, "feedback": "Correct! You printed two messages."}
    return {
        "passed": False,
        "feedback": "Print two different messages (two print statements or two lines of output).",
        "hint": "Use two print() calls with different strings.",
    }