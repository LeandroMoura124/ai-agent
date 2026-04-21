from __future__ import annotations

import os
from functools import lru_cache

from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()


class Settings(BaseModel):
    app_name: str = Field(default="AI Customer Support Agent")
    app_version: str = Field(default="0.1.0")
    openai_api_key: str = Field(default_factory=lambda: os.getenv("OPENAI_API_KEY", ""))
    openai_model: str = Field(default="gpt-4o-mini")
    openai_temperature: float = Field(default=0.2)
    memory_max_messages: int = Field(default=20)
    memory_max_interactions: int = Field(default=10)


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
