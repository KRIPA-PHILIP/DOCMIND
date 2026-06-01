history_store = {}


def save_chat(session_id, question, answer):
    print("\nSAVE_CHAT CALLED")

    if session_id not in history_store:
        history_store[session_id] = []

    history_store[session_id].append({
        "question": question,
        "answer": answer
    })

    print(history_store)


def get_history(session_id):
    print("\nGET_HISTORY CALLED")
    print(history_store)

    return history_store.get(session_id, [])