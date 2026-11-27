"""Chamada ao modelo"""
from google import genai
from google.genai import errors, types
from google.genai.types import GenerateContentResponse

from config import Config

try:
    import httpx2 as httpx
except ImportError:
    import httpx


def chave_valida(client: genai.Client) -> bool:
    try:
        next(iter(client.models.list()), None)
        return True
    except errors.ClientError as e:
        if e.code in (400, 401, 403) and "API key" in (e.message or ""):
            return False
        raise


def modelo_valido(client: genai.Client, model: str) -> bool:
    try:
        client.models.get(model=model)
        return True
    except errors.ClientError as e:
        if e.code == 404:
            return False
        raise


def criar_cliente(config: Config) -> genai.Client:
    """Cria o cliente e valida chave e modelo uma única vez."""
    client = genai.Client(
        api_key=config.api_key,
        http_options=types.HttpOptions(timeout=config.timeout_ms),
    )

    if not chave_valida(client):
        raise ValueError("Chave de API inválida")
    if not modelo_valido(client, config.model):
        raise ValueError(f"Modelo '{config.model}' não encontrado")

    return client


def chamar_modelo(
    client: genai.Client, config: Config, conteudo: str
) -> GenerateContentResponse:
    try:
        return client.models.generate_content(model=config.model, contents=conteudo)
    except httpx.TimeoutException as e:
        raise TimeoutError("A API não respondeu a tempo") from e
    except errors.ServerError as e:
        raise RuntimeError(f"Erro no servidor da API: {e.message}") from e
