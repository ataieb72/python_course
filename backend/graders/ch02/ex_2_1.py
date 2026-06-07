"""Exercise 2-1: Simple Message — store a message in a variable and print it."""


def grade(stdout: str, stderr: str, code: str) -> dict:
    if stderr.strip():
        return {"passed": False, "feedback": f"Error:\n{stderr.strip()}"}
    if "=" not in code or "print" not in code:
        return {
            "passed": False,
            "feedback": "Store a message in a variable, then print it.",
            "hint": 'Try: message = "Hello"\nprint(message)',
        }
    if stdout.strip():
        return {"passed": True, "feedback": "Correct! You stored a message and printed it."}
    return {
        "passed": False,
        "feedback": "Your program should print the message.",
        "actual": "(no output)",
    }