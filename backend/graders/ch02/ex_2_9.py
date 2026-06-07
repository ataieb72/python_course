"""Exercise 2-9: Favorite Number — store and print a favorite number."""


def grade(stdout: str, stderr: str, code: str) -> dict:
    if stderr.strip():
        return {"passed": False, "feedback": f"Error:\n{stderr.strip()}"}
    has_number = any(char.isdigit() for char in code)
    if has_number and "=" in code and "print" in code and stdout.strip():
        return {"passed": True, "feedback": "Correct! You stored and printed your favorite number."}
    return {
        "passed": False,
        "feedback": "Store your favorite number in a variable and print a message about it.",
        "hint": 'number = 7\nprint(f"My favorite number is {number}.")',
    }