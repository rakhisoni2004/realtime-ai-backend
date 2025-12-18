def generate_summary(events: list[dict]) -> str:
    """
    Mock summary generator.
    Baad me yahin real LLM call lagega.
    """
    user_msgs = [e["content"] for e in events if e["role"] == "user"]

    if not user_msgs:
        return "No conversation happened."

    return f"User discussed {len(user_msgs)} messages. Main topic: {user_msgs[0][:50]}"
