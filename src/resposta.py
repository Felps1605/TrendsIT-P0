"""Tratamento da resposta: valida o objeto devolvido e extrai o texto útil."""
from google.genai.types import GenerateContentResponse


def extrair_texto(resposta: GenerateContentResponse) -> str:
    if not resposta.candidates:
        motivo = getattr(resposta.prompt_feedback, "block_reason", None)
        raise ValueError(f"Resposta sem candidatos (bloqueio: {motivo})")

    finish = resposta.candidates[0].finish_reason
    if finish and finish.name not in ("STOP", "MAX_TOKENS"):
        raise ValueError(f"Geração interrompida: {finish.name}")

    texto = (resposta.text or "").strip()
    if not texto:
        raise ValueError("Resposta vazia do modelo")

    return texto
