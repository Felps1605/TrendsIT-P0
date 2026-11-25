import os
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types
from google.genai.types import GenerateContentResponse
try:
    import httpx2 as httpx
except ImportError:
    import httpx
TIMEOUT_LIMIT = 10000
def chave_valida(client) -> bool:
    try:
        next(iter(client.models.list()), None)
        return True
    except errors.ClientError:
        return False

def modelo_valido(client, model: str)-> bool:
    try:
        client.models.get(model = model)
        return True
    except errors.ClientError as e:
        if e.code == 404:
            return False
        raise

def request(prompt: str, entrada: str, detalhes: bool) -> str | GenerateContentResponse:

    load_dotenv()

    api_key = os.getenv("GENAI_API_KEY")
    model = os.getenv("GENAI_MODEL")

    if not api_key:
        raise ValueError("Chave de API não especificada")

    if not model:
        raise ValueError("Modelo LLM não especificado")

    client = genai.Client(
        api_key = api_key,
        http_options = types.HttpOptions(timeout = TIMEOUT_LIMIT)
        )

    if not chave_valida(client):
        raise ValueError("Chave de API inválida")

    if not modelo_valido(client, model):
        raise ValueError(f"Modelo '{model}' não encontrado")
    try:
        resposta = client.models.generate_content(
            model = model,
            contents = f"{prompt} {entrada}"
            )
    except httpx.TimeoutException as e:
        raise TimeoutError("A API não respondeu a tempo") from e
    except errors.ServerError as e: 
        raise RuntimeError(f"Erro no servidor da API: {e.message}") from e

    if not detalhes:
        return resposta.text
    return resposta
