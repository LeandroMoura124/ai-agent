from __future__ import annotations

from collections import defaultdict

from app.config import get_settings
from app.schemas import Message

settings = get_settings()

_memory_store: dict[str, list[Message]] = defaultdict(list)


def get_history(session_id: str) -> list[Message]:
    return list(_memory_store.get(session_id, []))


def add_message(session_id: str, message: Message) -> None:
    history = _memory_store[session_id]
    history.append(message)
    max_messages = settings.memory_max_interactions * 2
    if len(history) > max_messages:
        _memory_store[session_id] = history[-max_messages:]


def clear_history(session_id: str) -> None:
    _memory_store.pop(session_id, None)
