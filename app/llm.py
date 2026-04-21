from __future__ import annotations

import logging

from openai import OpenAI

from app.config import get_settings
from app.schemas import Message

logger = logging.getLogger(__name__)


def generate_response(messages: list[Message]) -> str:
    settings = get_settings()
    if not settings.openai_api_key:
        raise ValueError("OPENAI_API_KEY nao configurada.")

    client = OpenAI(api_key=settings.openai_api_key)
    logger.info("Chamando OpenAI com %s mensagens.", len(messages))

    response = client.chat.completions.create(
        model=settings.openai_model,
        temperature=settings.openai_temperature,
        messages=[message.model_dump() for message in messages],
    )

    content = response.choices[0].message.content
    if not content:
        raise ValueError("A resposta do modelo veio vazia.")
    return content
