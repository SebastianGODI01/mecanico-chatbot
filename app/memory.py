from typing import List, Dict

# Estructura: {"role": "user" | "assistant", "content": str}
conversation_history: List[Dict[str, str]] = []


def get_history() -> List[Dict[str, str]]:
    return conversation_history


def add_message(role: str, content: str) -> None:
    conversation_history.append({"role": role, "content": content})


def clear_history() -> None:
    conversation_history.clear()
