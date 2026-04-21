from __future__ import annotations

import logging
from typing import Any

logger = logging.getLogger(__name__)


def get_order_status(order_id: str) -> dict[str, Any]:
    logger.info("Consultando status do pedido: %s", order_id)
    return {
        "order_id": order_id,
        "status": "em_transporte",
        "estimated_delivery": "2026-04-25",
        "last_update": "Saiu do centro de distribuicao e esta a caminho do destino.",
    }


def get_customer_info(customer_id: str) -> dict[str, Any]:
    logger.info("Consultando dados do cliente: %s", customer_id)
    return {
        "customer_id": customer_id,
        "name": "Cliente Exemplo",
        "email": "cliente.exemplo@empresa.com",
        "plan": "premium",
        "account_status": "ativa",
    }
