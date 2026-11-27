"""Carregamento da configuração do ambiente"""
import os
from dataclasses import dataclass

from dotenv import load_dotenv

# A API recusa prazos menores que 10 s (400 INVALID_ARGUMENT).
TIMEOUT_MS = 30_000


@dataclass(frozen=True)
class Config:
    api_key: str
    model: str
    timeout_ms: int = TIMEOUT_MS


def carregar_config() -> Config:
    load_dotenv()

    api_key = os.getenv("GENAI_API_KEY")
    model = os.getenv("GENAI_MODEL")

    if not api_key:
        raise ValueError("Chave de API não especificada")
    if not model:
        raise ValueError("Modelo LLM não especificado")

    return Config(api_key=api_key, model=model)
