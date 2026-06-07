"""Exercise 2-4: Name Cases — print a name in lower, upper, and title case."""


def grade(stdout: str, stderr: str, code: str) -> dict:
    if stderr.strip():
        return {"passed": False, "feedback": f"Error:\n{stderr.strip()}"}
    uses_methods = any(m in code for m in (".lower()", ".upper()", ".title()"))
    lines = [line.strip() for line in stdout.splitlines() if line.strip()]
    if uses_methods and len(lines) >= 3:
        return {"passed": True, "feedback": "Correct! You printed the name in three cases."}
    return {
        "passed": False,
        "feedback": "Print the same name in lowercase, uppercase, and title case.",
        "hint": "Use name.lower(), name.upper(), and name.title().",
    }