"""Exercise 2-10: Adding Comments — include a comment and print a message."""


def grade(stdout: str, stderr: str, code: str) -> dict:
    if stderr.strip():
        return {"passed": False, "feedback": f"Error:\n{stderr.strip()}"}
    comment_lines = [
        line for line in code.splitlines()
        if line.strip().startswith("#") and "Write your code here" not in line
    ]
    if comment_lines and stdout.strip():
        return {"passed": True, "feedback": "Correct! Your code includes a comment and prints output."}
    return {
        "passed": False,
        "feedback": "Add at least one # comment explaining your code, then print a message.",
        "hint": "# This program greets the user\nprint('Hello!')",
    }