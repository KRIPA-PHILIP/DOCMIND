import os
from litellm import completion

MODEL = os.getenv(
    "LITELLM_MODEL",
    "groq/llama-3.1-8b-instant"
)


def rewrite_question(question, history):

    if not history:
        return question

    prompt = f"""
Conversation History:
{history}

Current Question:
{question}

Rewrite the current question into a standalone question.

Return only the rewritten question.
"""

    response = completion(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return (
        response
        .choices[0]
        .message
        .content
        .strip()
    )