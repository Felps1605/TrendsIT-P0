"""Preparação da solicitação"""

PROMPT = "resuma esse texto:"


def preparar_solicitacao(entrada: str, prompt: str = PROMPT) -> str:
    return f"{prompt} {entrada}"
