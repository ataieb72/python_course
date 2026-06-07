"""Exercise 2-7: Stripping Names — use strip(), lstrip(), rstrip()."""


def grade(stdout: str, stderr: str, code: str) -> dict:
    if stderr.strip():
        return {"passed": False, "feedback": f"Error:\n{stderr.strip()}"}
    uses_strip = any(s in code for s in (".strip()", ".lstrip()", ".rstrip()"))
    lines = [line for line in stdout.splitlines() if line.strip()]
    if uses_strip and len(lines) >= 3:
        return {"passed": True, "feedback": "Correct! You used strip(), lstrip(), and rstrip()."}
    return {
        "passed": False,
        "feedback": "Store a name with extra whitespace, then print strip(), lstrip(), and rstrip() results.",
        "hint": 'name = "  ada  "\nprint(name.strip())',
    }