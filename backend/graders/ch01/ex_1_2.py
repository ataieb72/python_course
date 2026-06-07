"""Exercise 1-2: Hello World Typos — print Hello Python world!"""


def grade(stdout: str, stderr: str, code: str) -> dict:
    if stderr.strip():
        return {
            "passed": False,
            "feedback": f"Fix the error first:\n{stderr.strip()}",
            "hint": "Check spelling in your print() call and string.",
        }
    target = "hello python world"
    if target in stdout.lower():
        return {"passed": True, "feedback": "Correct! Hello Python world!"}
    return {
        "passed": False,
        "feedback": "Expected output to contain 'Hello Python world!'",
        "expected": "Hello Python world!\n",
        "actual": stdout.strip() or "(no output)",
        "hint": "Fix the typos in the message string and print() function name.",
    }