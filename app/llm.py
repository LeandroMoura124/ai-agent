from __future__ import annotations

import logging

from openai import APIConnectionError, APIStatusError, OpenAI, RateLimitError

from app.config import get_settings
from app.schemas import Message

logger = logging.getLogger(__name__)


class LLMError(Exception):
    """Erro base para falhas de integracao com o LLM."""


class LLMRateLimitError(LLMError):
    """Erro para limite, quota ou indisponibilidade temporaria."""


class LLMServiceError(LLMError):
    """Erro generico de servico externo."""


def generate_response(messages: list[Message]) -> str:
    settings = get_settings()
    if not settings.openai_api_key:
        raise ValueError("OPENAI_API_KEY nao configurada.")

    client = OpenAI(api_key=settings.openai_api_key)
    logger.info("Chamando OpenAI com %s mensagens.", len(messages))

    try:
        response = client.chat.completions.create(
            model=settings.openai_model,
            temperature=settings.openai_temperature,
            messages=[message.model_dump() for message in messages],
        )
    except RateLimitError as exc:
        logger.warning("OpenAI retornou rate limit/quota: %s", exc)
        raise LLMRateLimitError(
            "O servico de IA esta temporariamente indisponivel por limite de uso ou quota."
        ) from exc
    except APIConnectionError as exc:
        logger.warning("Falha de conexao com OpenAI: %s", exc)
        raise LLMServiceError(
            "Nao foi possivel conectar ao servico de IA no momento."
        ) from exc
    except APIStatusError as exc:
        logger.warning("OpenAI retornou erro de status: %s", exc)
        raise LLMServiceError(
            "O servico de IA retornou um erro inesperado."
        ) from exc

    content = response.choices[0].message.content
    if not content:
        raise ValueError("A resposta do modelo veio vazia.")
    return content
