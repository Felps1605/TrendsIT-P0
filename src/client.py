import os
from dotenv import load_dotenv
from google import genai
from google.genai import errors
from google.genai.types import GenerateContentResponse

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

    client = genai.Client(api_key = api_key)

    if not chave_valida(client):
        raise ValueError("Chave de API inválida")

    if not modelo_valido(client, model):
        raise ValueError(f"Modelo '{model}' não encontrado")

    resposta = client.models.generate_content(
        model = model,
        contents = f"{prompt} {entrada}"
        )

    if not detalhes:
        return resposta.text
    return resposta
