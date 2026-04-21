from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    session_id: str = Field(..., min_length=1, description="Identificador da sessao.")
    message: str = Field(..., min_length=1, description="Mensagem enviada pelo usuario.")


class ChatResponse(BaseModel):
    response: str
    session_id: str


class Message(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str
