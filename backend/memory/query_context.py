conversation_store = {}


def save_question(session_id, question):
    """
    Store user questions for a session.
    Keep only last 5 questions.
    """

    if session_id not in conversation_store:
        conversation_store[session_id] = []

    conversation_store[session_id].append(question)

    # Keep only recent 5 questions
    conversation_store[session_id] = (
        conversation_store[session_id][-5:]
    )


def get_history(session_id):
    """
    Return conversation history for a session.
    """

    return conversation_store.get(
        session_id,
        []
    )