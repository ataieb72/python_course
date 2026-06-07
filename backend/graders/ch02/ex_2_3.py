"""Exercise 2-3: Personal Message — use a name variable in a greeting."""


def grade(stdout: str, stderr: str, code: str) -> dict:
    if stderr.strip():
        return {"passed": False, "feedback": f"Error:\n{stderr.strip()}"}
    has_name_var = any(part in code.lower() for part in ("name", "first_name", "person"))
    if has_name_var and "print" in code and stdout.strip():
        return {"passed": True, "feedback": "Correct! You used a name variable in a personal message."}
    return {
        "passed": False,
        "feedback": "Store a name in a variable and print a personalized message.",
        "hint": 'name = "Ada"\nprint(f"Hello, {name}!")',
    }