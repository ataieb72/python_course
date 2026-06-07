"""Exercise 2-6: Famous Quote 2 — print a quote with whitespace characters."""


def grade(stdout: str, stderr: str, code: str) -> dict:
    if stderr.strip():
        return {"passed": False, "feedback": f"Error:\n{stderr.strip()}"}
    uses_whitespace = "\\n" in code or "\\t" in code or "\n" in repr(code)
    if stdout.strip() and (uses_whitespace or len(stdout.splitlines()) > 1):
        return {"passed": True, "feedback": "Correct! You printed a quote with whitespace."}
    return {
        "passed": False,
        "feedback": "Print a famous quote using tabs or newlines (\\t or \\n).",
        "hint": "Use \\n or \\t inside your string to add line breaks or tabs.",
    }