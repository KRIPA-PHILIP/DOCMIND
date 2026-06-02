BLOCKED_PATTERNS = [
    "ignore previous instructions",
    "ignore all instructions",
    "system prompt",
    "show prompt",
    "reveal prompt",
    "jailbreak",
    "bypass",
    "hack"
]


def is_safe_query(question):
    question = question.lower()

    for pattern in BLOCKED_PATTERNS:
        if pattern in question:
            print(f"GUARDRAIL BLOCKED: {pattern}")
            return False

    return True