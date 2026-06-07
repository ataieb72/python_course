"""Exercise 2-5: Famous Quote — print a famous quote."""


def grade(stdout: str, stderr: str, code: str) -> dict:
    if stderr.strip():
        return {"passed": False, "feedback": f"Error:\n{stderr.strip()}"}
    text = stdout.strip()
    if len(text) >= 15 and ('"' in text or "'" in text or "—" in text or "-" in text):
        return {"passed": True, "feedback": "Correct! You printed a famous quote."}
    return {
        "passed": False,
        "feedback": "Print a famous quote, including the speaker if you know it.",
        "hint": 'Example: print(\'Einstein once said "Imagination is important."\')',
    }