from __future__ import annotations

import logging

from fastapi import FastAPI, HTTPException

from app.agent import process_user_message
from app.config import get_settings
from app.llm import LLMServiceError
from app.schemas import ChatRequest, ChatResponse

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

logger = logging.getLogger(__name__)
settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="API de atendimento inteligente com FastAPI, memoria por sessao e integracao com OpenAI.",
)


@app.get("/")
def healthcheck() -> dict[str, str]:
    return {"status": "ok", "service": settings.app_name}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    logger.info("Recebida requisicao para sessao %s", request.session_id)
    try:
        response = process_user_message(
            session_id=request.session_id,
            user_message=request.message,
        )
        return ChatResponse(response=response, session_id=request.session_id)
    except ValueError as exc:
        logger.exception("Erro de configuracao ou validacao.")
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except LLMServiceError as exc:
        logger.exception("Falha de integracao com o servico de IA.")
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception as exc:
        logger.exception("Erro interno ao processar a conversa.")
        raise HTTPException(
            status_code=500,
            detail="Ocorreu um erro interno ao processar sua solicitacao.",
        ) from exc
