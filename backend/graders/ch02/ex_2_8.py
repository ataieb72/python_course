"""Exercise 2-8: Number Eight — print the result of 8 + 8."""


def grade(stdout: str, stderr: str, code: str) -> dict:
    if stderr.strip():
        return {"passed": False, "feedback": f"Error:\n{stderr.strip()}"}
    if "16" in stdout:
        return {"passed": True, "feedback": "Correct! 8 + 8 equals 16."}
    return {
        "passed": False,
        "feedback": "Print the result of adding 8 + 8 (should be 16).",
        "expected": "16",
        "actual": stdout.strip() or "(no output)",
        "hint": "print(8 + 8)",
    }