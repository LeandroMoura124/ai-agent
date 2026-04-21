from __future__ import annotations

import json
import logging
import re

from app.llm import LLMRateLimitError, generate_response
from app.memory import add_message, get_history
from app.prompts import SYSTEM_PROMPT
from app.schemas import Message
from app.tools import get_customer_info, get_order_status

logger = logging.getLogger(__name__)


def _extract_reference_id(message: str, fallback_prefix: str) -> str:
    match = re.search(r"\b\d+\b", message)
    if match:
        return match.group(0)
    return f"{fallback_prefix}-demo"


def _run_tools_if_needed(user_message: str) -> list[str]:
    tool_outputs: list[str] = []
    lowered_message = user_message.lower()

    if "pedido" in lowered_message:
        order_id = _extract_reference_id(user_message, "pedido")
        order_data = get_order_status(order_id)
        tool_outputs.append(
            "Dados da ferramenta de pedido:\n" + json.dumps(order_data, ensure_ascii=False, indent=2)
        )

    if "cliente" in lowered_message:
        customer_id = _extract_reference_id(user_message, "cliente")
        customer_data = get_customer_info(customer_id)
        tool_outputs.append(
            "Dados da ferramenta de cliente:\n" + json.dumps(customer_data, ensure_ascii=False, indent=2)
        )

    return tool_outputs


def _build_fallback_response(user_message: str, tool_outputs: list[str]) -> str:
    lowered_message = user_message.lower()
    response_parts: list[str] = [
        "No momento, o servico principal de IA esta indisponivel por limite de uso."
    ]

    if "pedido" in lowered_message:
        order_id = _extract_reference_id(user_message, "pedido")
        order_data = get_order_status(order_id)
        response_parts.append(
            (
                f"Mas consegui consultar seu pedido {order_data['order_id']}: "
                f"o status atual e '{order_data['status']}' e a previsao de entrega e "
                f"{order_data['estimated_delivery']}."
            )
        )

    if "cliente" in lowered_message:
        customer_id = _extract_reference_id(user_message, "cliente")
        customer_data = get_customer_info(customer_id)
        response_parts.append(
            (
                f"Tambem localizei o cadastro do cliente {customer_data['customer_id']}: "
                f"{customer_data['name']}, plano {customer_data['plan']} e conta "
                f"{customer_data['account_status']}."
            )
        )

    if not tool_outputs:
        response_parts.append(
            "Tente novamente em alguns instantes. Se preferir, reformule a pergunta com um numero de pedido ou identificador de cliente."
        )

    return " ".join(response_parts)


def process_user_message(session_id: str, user_message: str) -> str:
    logger.info("Processando mensagem da sessao %s", session_id)

    history = get_history(session_id)
    tool_outputs = _run_tools_if_needed(user_message)

    messages: list[Message] = [Message(role="system", content=SYSTEM_PROMPT), *history]
    messages.append(Message(role="user", content=user_message))

    if tool_outputs:
        tool_context = (
            "Contexto adicional de ferramentas internas disponivel para responder ao usuario:\n\n"
            + "\n\n".join(tool_outputs)
        )
        messages.append(Message(role="assistant", content=tool_context))

    try:
        assistant_response = generate_response(messages)
    except LLMRateLimitError:
        assistant_response = _build_fallback_response(user_message, tool_outputs)

    add_message(session_id, Message(role="user", content=user_message))
    add_message(session_id, Message(role="assistant", content=assistant_response))

    return assistant_response
